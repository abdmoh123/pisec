"""Factory for choosing between camera types."""

from pisec_cam.config import picamera2_available, settings
from pisec_cam.core.cameras.camera import Camera
from pisec_cam.core.cameras.dummy_camera import DummyCamera
from pisec_cam.core.cameras.opencv_camera import OpenCVCamera
from pisec_cam.core.types.camera_type import CameraType


def create_camera(camera_type: CameraType) -> Camera:
    """Creates a camera of the given type.

    Args:
        camera_type: The type of camera to create.

    Returns:
        A new camera object of the given type.
    """
    match camera_type:
        case CameraType.PI:
            if not picamera2_available():
                raise ValueError(
                    "Cannot use Pi camera if picamera2 not installed"
                )

            # Import must be done here to prevent errors on non-pi systems
            from pisec_cam.core.cameras.picamera import PiCamera

            return PiCamera()
        case CameraType.OPENCV:
            # You can override this by setting the OPENCV_CAMERA_ID env variable
            return OpenCVCamera(settings.opencv_camera_id)
        case CameraType.DUMMY:
            return DummyCamera()
