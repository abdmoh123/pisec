"""Factory for creating stream settings."""

from pisec_cam.core.stream_settings import StreamSettings
from pisec_cam.core.types.camera_type import CameraType
from pisec_cam.core.types.video_codec import VideoCodec


def create_stream_settings(
    camera_type: CameraType, duration_s: float
) -> StreamSettings:
    """Creates stream settings based on the camera.

    Args:
        camera_type: The type of camera to create.
        duration_s: How long a video should be recorded

    Returns:
        Stream settings suitable for the camera type.
    """
    match camera_type:
        case CameraType.PI:
            return StreamSettings(
                duration_s=duration_s,
                codec=VideoCodec.H264,
                bitrate=10_000_000,
            )
        case CameraType.OPENCV | CameraType.DUMMY:
            return StreamSettings(
                duration_s=duration_s,
                codec=VideoCodec.MPEG4,
                bitrate=10_000_000,
            )
