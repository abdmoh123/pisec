"""Tests for the camera service."""

import dataclasses
import re
from pathlib import Path

from pytest_mock import MockFixture

from pisec_cam.config import settings
from pisec_cam.core.cameras.camera import Camera
from pisec_cam.core.serializers.serializer import Serializer
from pisec_cam.core.stream_settings import StreamSettings
from pisec_cam.core.types.camera_type import CameraType
from pisec_cam.services.camera_service import CameraService
from pisec_cam.services.factories.stream_settings_factory import (
    create_stream_settings,
)
from pisec_cam.services.file_manager import FileManager
from pisec_cam.services.file_name_generator import FileNameGenerator


def test_camera_service_record_video(mocker: MockFixture) -> None:
    """Test the camera service."""
    mocked_camera = mocker.MagicMock(spec=Camera)
    mocked_serializer = mocker.MagicMock(spec=Serializer)
    mocked_file_manager = mocker.MagicMock(spec=FileManager)

    # Since this function is mocked, the stream_video_to_file function will
    # never be called, so no need to mock that
    mock_save_video = mocker.patch.object(mocked_file_manager, "save_video")

    # Disable the Path mkdir method to prevent creating directories
    _ = mocker.patch.object(Path, "mkdir")

    camera_service = CameraService(
        mocked_camera, mocked_serializer, mocked_file_manager
    )

    # Call the method
    camera_service.record_video(0)

    # Check if writing the file was attempted
    mock_save_video.assert_called_once()

    # Force camera type to be dummy
    _ = mocker.patch(
        "pisec_cam.config.settings",
        new=dataclasses.replace(settings, camera_type=CameraType.DUMMY),
    )

    # Read passed arguments to the mocked file manager
    actual_camera: Camera
    stream_settings: StreamSettings
    file_name_generator: FileNameGenerator
    actual_camera, stream_settings, file_name_generator = (  # pyright: ignore[reportAny]
        mock_save_video.call_args.args
    )

    # Passed camera should be the same as the one in the camera service
    assert actual_camera == mocked_camera
    # Stream settings should be the dummy one
    assert stream_settings == create_stream_settings(CameraType.DUMMY, 0)

    # Check if the file path generator is correct
    generated_file_name: str = file_name_generator()
    assert re.match(
        r"video-\d{4}-\d{2}-\d{2}_\d{2}-\d{2}-\d{2}\.mp4",
        generated_file_name,
    )
    assert generated_file_name.split(".")[-1] == "mp4"
