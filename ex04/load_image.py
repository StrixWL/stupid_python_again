import imageio.v2 as iio
import numpy as np


def ft_load(path: str) -> np.ndarray:
    """Load an RGB image from disk and return it as a NumPy array.

    Args:
        path: File path to the image.

    Returns:
        The loaded RGB image array.

    Raises:
        TypeError: If path is not a string.
        ValueError: If the file is not an RGB image.
    """
    if not isinstance(path, str):
        raise TypeError("Path must be a string")
    img = iio.imread(path)
    if img.ndim != 3 or img.shape[2] != 3:
        raise ValueError("Image is not in RGB format")
    return img
