"""Manages the video files."""

from dataclasses import dataclass
from pathlib import Path

from pisec_cam.typing import MatLike

from pisec_cam.core.cameras.camera import Camera
from pisec_cam.core.serializers.serializer import Serializer
from pisec_cam.core.stream_settings import StreamSettings
from pisec_cam.services.file_name_generator import FileNameGenerator


@dataclass(frozen=True)
class FileManager:
    """Manages the video files directory.

    Attributes:
        directory: The directory to save the files to.
        max_files: The maximum number of files to keep in the directory.
    """

    directory: Path
    max_files: int

    def __is_full(self, num_files: int) -> bool:
        """Checks if the directory is full [private function].

        Setting a negative number will disable this check.

        Args:
            num_files: The number of files in the directory.

        Returns:
            True if the directory is full, False otherwise.
        """
        return self.max_files > 0 and num_files >= self.max_files

    def save_video(
        self,
        camera: Camera,
        settings: StreamSettings,
        file_name_generator: FileNameGenerator,
    ) -> None:
        """Saves a video or image to the directory.

        Also ensures the max number of files is not exceeded.

        Args:
            camera: The camera object that will stream the video to the file.
            settings: What settings the streaming process will take (codec,
                bitrate, duration).
            file_name_generator: Function to generate the file name.

        Raises:
            FileExistsError: If the file already exists.
        """
        # Ensure the max number of files is not exceeded
        while self.__is_full(len(self.get_files())):
            self.delete_oldest_file()

        # Ensure no files are overwritten
        file_path = self.directory / file_name_generator()
        if file_path.exists():
            raise FileExistsError(file_path)

        # WARN: Can raise errors
        camera.stream_video_to_file(file_path, settings)

    def save_data(
        self,
        data: list[MatLike] | MatLike,
        file_name_generator: FileNameGenerator,
        serializer: Serializer,
    ) -> None:
        """Saves a video or image to the directory.

        Also ensures the max number of files is not exceeded.

        Args:
            data: The video or image data to save.
            file_name_generator: Function to generate the file name.
            serializer: The serializer to use to save the file.

        Raises:
            FileExistsError: If the file already exists.
        """
        # Ensure the max number of files is not exceeded
        while self.__is_full(len(self.get_files())):
            self.delete_oldest_file()

        # Ensure no files are overwritten
        file_path = self.directory / file_name_generator()
        if file_path.exists():
            raise FileExistsError(file_path)

        # Save the data as a video or image accordingly
        if isinstance(data, list):
            serializer.write_video(data, file_path)
        else:
            # WARN: Can raise a SerializationError
            serializer.write_image(data, file_path)

    def get_files(self) -> list[Path]:
        """Reads a list of files in the set directory.

        Returns:
            A list of the files in the directory.
        """
        return list(self.directory.iterdir())

    def get_latest_file(self) -> Path:
        """Gets the path for the latest file saved.

        Returns:
            The path to the latest file.
        """
        files = list(self.directory.iterdir())
        if len(files) == 0:
            raise FileNotFoundError("No files found in directory")

        return max(files, key=lambda f: f.stat().st_mtime)

    def delete_oldest_file(self) -> None:
        """Deletes the oldest file in the directory."""
        files = list(self.directory.iterdir())
        # Don't try to delete a file if no files exist
        if len(files) > 0:
            oldest_file = min(files, key=lambda f: f.stat().st_mtime)
            oldest_file.unlink()
