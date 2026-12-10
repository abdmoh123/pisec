"""Data structures used by the camera state machine."""

from dataclasses import dataclass

from pisec_cam.core.cameras.camera import Camera
from pisec_cam.core.state_machine import SMContext
from pisec_cam.core.stream_settings import StreamSettings
from pisec_cam.services.file_manager import FileManager
from pisec_cam.services.motion.motion_detector import MotionDetectorService


@dataclass(frozen=True)
class CameraSettings:
    """Settings for the camera."""

    stream_settings: StreamSettings

    wait_time_ms: float = 1000
    detect_delta_ms: float = 500


@dataclass
class CameraCtx(SMContext):
    """Data to be used by the camera state machine."""

    camera: Camera
    motion_detector: MotionDetectorService
    file_manager: FileManager

    settings: CameraSettings
