"""Camera service containing business logic for running the camera."""

from dataclasses import dataclass

# TODO: Remove dependency on opencv for MatLike data structure
from cv2.typing import MatLike

from pisec_cam.config import settings
from pisec_cam.core.cameras.camera import Camera
from pisec_cam.core.serializers.serializer import Serializer
from pisec_cam.services.factories.stream_settings_factory import (
    create_stream_settings,
)
from pisec_cam.services.file_manager import FileManager
from pisec_cam.services.file_name_generator import (
    generate_timestamp_photo_name,
    generate_timestamp_video_name,
)


@dataclass(frozen=True)
class CameraService:
    """Camera service containing business logic for running the camera.

    Attributes:
        camera: The camera to use.
        serializer: The serializer to use.
        file_manager: The file manager to use.
    """

    camera: Camera
    serializer: Serializer
    file_manager: FileManager

    def record_video(self, seconds: float) -> None:
        """Creates a video recording of the camera.

        Args:
            seconds: The number of seconds to record.
        """
        stream_settings = create_stream_settings(settings.camera_type, seconds)

        print(
            f"Recording for {seconds}s to {generate_timestamp_video_name()}..."
        )
        self.file_manager.save_video(
            self.camera, stream_settings, generate_timestamp_video_name
        )
        print("Video saved succesfully!")

    def take_photo(self) -> None:
        """Captures a frame from the camera and saves it to a file."""
        print("Taking photo...")
        data: MatLike = self.camera.capture_frame()
        print("Photo taken successfully!")

        print(f"Saving photo: {generate_timestamp_photo_name()}...")
        self.file_manager.save_data(
            data, generate_timestamp_photo_name, self.serializer
        )
        print("Image saved successfully!")
