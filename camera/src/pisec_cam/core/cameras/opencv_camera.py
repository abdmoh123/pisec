"""Generic camera implementation using opencv."""

import time
from dataclasses import dataclass
from pathlib import Path
from types import TracebackType
from typing import Self

from cv2 import (  # type: ignore[attr-defined]
    CAP_PROP_FRAME_HEIGHT,
    CAP_PROP_FRAME_WIDTH,
    VideoCapture,
    VideoWriter,
    VideoWriter_fourcc,  # pyright: ignore[reportAttributeAccessIssue, reportUnknownVariableType]
)

from pisec_cam.core.cameras.utils import generate_black_frame
from pisec_cam.core.stream_settings import StreamSettings
from pisec_cam.core.types.video_codec import VideoCodec
from pisec_cam.typing import MatLike


@dataclass
class OpenCVCamera:
    """Generic camera implementation using opencv.

    Attributes:
        camera: The internal camera object used by the class. For usability's
            sake, the field is exposed publicly.
    """

    _camera_id: int
    _fps: float
    camera: VideoCapture | None = None

    def __init__(self, camera_id: int = 0) -> None:
        """Initializes the camera.

        Args:
            camera_id: The internal id of the camera to use, defaults to 0 (main
              camera).
        """
        self._camera_id = camera_id
        self.enable()

        if self.camera is None:
            raise RuntimeError("Camera is not enabled")

        # Get estimate FPS
        time_start: float = time.monotonic()
        for _ in range(30):
            # Ignore any failed frame reads (not important for estimating FPS)
            __ = self.camera.read()
        time_end: float = time.monotonic()
        self._fps = 30.0 / (time_end - time_start)

    def __enter__(self) -> Self:
        """Method for use with the 'with' statement."""
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> None:
        """Releases the camera."""
        self.disable()

    @property
    def fps(self) -> float:
        """The fps of the camera.

        Returns:
            The configured frame-rate of the camera.
        """
        return self._fps

    def capture_frame(self) -> MatLike:
        """Captures the current frame from the camera.

        Returns:
            The current frame from the camera at the time of the function call.
        """
        if self.camera is None:
            raise RuntimeError("Camera is not enabled")

        ret, frame = self.camera.read()
        if not ret:
            raise RuntimeError("Failed to capture frame")
        return frame

    def start_recording(self, time_s: float = 600) -> list[MatLike]:
        """Starts the camera recording routine.

        Args:
            time_s: The number of seconds to record, defaults to 600s (10mins).

        Returns:
            A list of frames captured during the recording.
        """
        if self.camera is None:
            raise RuntimeError("Camera is not enabled")

        # Fallback frame if first frame failed to be captured
        width: int = int(self.camera.get(CAP_PROP_FRAME_WIDTH))
        height: int = int(self.camera.get(CAP_PROP_FRAME_HEIGHT))
        black_frame = generate_black_frame(width, height)

        # NOTE: On slower computers, the error handling inside the loop might
        # make the actual FPS be slightly different from the input one, which
        # would result in slightly longer video lengths (e.g. 6s instead of 5s)
        print("Recording started...")
        frames: list[MatLike] = []
        dropped_frames: int = 0
        time_end: float = time.monotonic() + time_s
        while time.monotonic() < time_end:
            ret, frame = self.camera.read()

            # If the frame couldn't be captured, drop it and use preivous one
            if not ret:
                if len(frames) == 0:
                    frames.append(black_frame)

                # Extend the previous frame to keep the frame pacing consistent
                frame = frames[len(frames) - 1]
                dropped_frames += 1

            frames.append(frame)
        print(f"Captured {len(frames)} frames, dropped {dropped_frames} frames")

        return frames

    def stream_video_to_file(
        self, file_path: Path, settings: StreamSettings
    ) -> None:
        """Streams data straight to the file instead of keeping it in memory."""
        if self.camera is None:
            raise RuntimeError("Camera is not enabled")

        width: int = int(self.camera.get(CAP_PROP_FRAME_WIDTH))
        height: int = int(self.camera.get(CAP_PROP_FRAME_HEIGHT))
        match settings.codec:
            case VideoCodec.MPEG4:
                writer = VideoWriter(
                    filename=file_path,
                    fourcc=VideoWriter_fourcc(*"mp4v"),  # pyright: ignore[reportUnknownArgumentType]
                    fps=self._fps,
                    frameSize=(width, height),
                )
            case _:
                raise NotImplementedError(
                    f"{settings.codec} codec not implemented"
                )

        # Fallback frame if first frame failed to be captured
        black_frame = generate_black_frame(width, height)

        print("Recording started...")
        time_end: float = time.monotonic() + settings.duration_s
        completed: bool = False
        previous_frame: MatLike | None = None
        try:
            # NOTE: On slower computers, the error handling might make the
            # actual FPS be slightly different from the input one, which would
            # result in slightly longer video lengths (e.g. 6s instead of 5s)
            while time.monotonic() < time_end:
                ret, frame = self.camera.read()
                if not ret:
                    frame = previous_frame or black_frame

                _ = writer.write(frame)
                previous_frame = frame

            completed = True
        finally:
            writer.release()
            # In case the streaming failed or was cut short/cancelled
            if not completed:
                file_path.unlink(missing_ok=True)
                print(f"Recording failed/cancelled: Deleted {file_path}")
        print(f"Finished recording to {file_path}")

    def enable(self) -> None:
        """Enables the camera."""
        if self.camera is not None:
            print("Camera already enabled")
            return

        self.camera = VideoCapture(self._camera_id)
        if not self.camera.isOpened():
            self.disable()
            raise RuntimeError("Failed to open camera")

        print(f"Camera {self._camera_id} enabled")

    def disable(self) -> None:
        """Disables the camera."""
        if self.camera is None:
            print("Camera already disabled")
            return

        if self.camera.isOpened():
            self.camera.release()
            print("Camera released")

        self.camera = None
        print("Camera disabled")
