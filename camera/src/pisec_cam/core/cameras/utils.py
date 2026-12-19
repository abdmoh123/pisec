"""Utility functions for use in cameras module."""

import numpy as np

from pisec_cam.typing import MatLike


def generate_black_frame(width: int, height: int) -> MatLike:
    """Generates a black frame with the given dimensions.

    Args:
        width: Width of frame in pixels
        height: Height of frame in pixels

    Returns:
        A black frame with given dimensions.
    """
    return np.zeros((height, width, 3), dtype=np.uint8)


def generate_white_frame(width: int, height: int) -> MatLike:
    """Generates a white frame with the given dimensions.

    Args:
        width: Width of frame in pixels
        height: Height of frame in pixels

    Returns:
        A white frame with given dimensions.
    """
    return np.full((height, width, 3), 255, dtype=np.uint8)
