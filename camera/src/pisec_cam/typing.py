"""Global type aliases."""

from typing import Any, TypeAlias

import numpy as np
from numpy.typing import NDArray

MatLike: TypeAlias = NDArray[np.integer[Any] | np.floating[Any]]  # pyright: ignore[reportExplicitAny]
