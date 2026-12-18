"""Protocol for camera implementations."""

from pathlib import Path
from types import TracebackType
from typing import Protocol, Self

from pisec_cam.typing import MatLike

from pisec_cam.core.stream_settings import StreamSettings


class Camera(Protocol):
    """Generic camera protocol."""

    def __enter__(self) -> Self:
        """Can be used to create a camera."""
        ...

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> None:
        """Releases the camera."""
        ...

    @property
    def fps(self) -> float:
        """The fps of the camera.

        Returns:
            The configured frame-rate of the camera.
        """
        ...

    def capture_frame(self) -> MatLike:
        """Captures the current frame from the camera.

        Returns:
            The current frame from the camera at the time of the function call.
        """
        ...

    def start_recording(self, time_s: float = 600) -> list[MatLike]:
        """Starts the camera recording routine.

        Args:
            time_s: The number of seconds to record, defaults to 600s (10mins).

        Returns:
            A list of frames captured during the recording.
        """
        ...

    def stream_video_to_file(
        self, file_path: Path, settings: StreamSettings
    ) -> None:
        """Streams video data straight to a file.

        Args:
            file_path: File path to stream the recording to.
            settings: Data to configure the stream's properties (e.g. codec).
        """
        ...

    def enable(self) -> None:
        """Enables the camera."""
        ...

    def disable(self) -> None:
        """Disables the camera."""
        ...
