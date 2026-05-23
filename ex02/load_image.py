import imageio.v2 as iio
import numpy as np


def ft_load(path: str) -> np.ndarray | None:
    """Load an RGB image from disk and return it as a NumPy array.

    Args:
        path: File path to the image.

    Returns:
        The loaded image array, or None if loading fails.
    """
    try:
        if not isinstance(path, str):
            raise TypeError("Path must be a string")
        img = iio.imread(path)
        if img.ndim != 3 or img.shape[2] != 3:
            raise ValueError("Image is not in RGB format")
        print("The shape of image is:", img.shape)
        return img
    except BaseException as e:
        print(e)
        return None
