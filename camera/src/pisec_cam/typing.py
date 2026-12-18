"""Global type aliases."""

from typing import Any

import numpy as np
from numpy.typing import NDArray

type MatLike = NDArray[np.integer[Any] | np.floating[Any]]  # pyright: ignore[reportExplicitAny]
