import numpy as np


def slice_me(family: list, start: int, end: int) -> list:
    """Return a slice of a 2D family array between start and end rows.

    Args:
        family: A 2D list representing family measurements.
        start: Starting row index.
        end: Ending row index (exclusive).

    Returns:
        A sliced 2D list, or an empty list if validation fails.
    """
    try:
        if not isinstance(family, list)\
                or not isinstance(start, int) or not isinstance(end, int):
            raise TypeError("Wrong value type")

        if len(family) == 0:
            raise ValueError("Empty list")

        try:
            family = np.array(family)
        except ValueError:
            raise ValueError("Wrong family input")

        if family.ndim != 2:
            raise ValueError("Family must be a 2D array")

        print("My shape is :", family.shape)
        newArr = family[start:end]
        print("My new shape is :", newArr.shape)
        return newArr.tolist()
    except BaseException as e:
        print("Couldnt apply slice method:", e)
        return []
