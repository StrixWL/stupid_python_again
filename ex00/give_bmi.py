def give_bmi(height: list[int | float], weight: list[int | float])\
                                                    -> list[int | float]:
    """Compute BMI values for matching height and weight lists.

    Args:
        height: List of heights in meters.
        weight: List of weights in kilograms.

    Returns:
        A list of BMI values or an empty list if an error occurs.
    """
    try:
        if len(height) != len(weight):
            raise ValueError("Height and weight have different sizes")
        bmi = []
        for i in range(len(height)):
            w, h = weight[i], height[i]
            if not isinstance(w, (int, float))\
                    or not isinstance(h, (int, float)):
                raise TypeError("Wrong input type")
            if w <= 0 or h <= 0:
                raise ValueError("Values must be positive")
            bmi.append(w / (h ** 2))
        return bmi
    except BaseException as e:
        print("Error computing bmi", e)
        return []


def apply_limit(bmi: list[int | float], limit: int) -> list[bool]:
    """Check which BMI values exceed a numeric limit.

    Args:
        bmi: List of BMI values.
        limit: Threshold value to compare against.

    Returns:
        A list of booleans indicating whether each BMI value is
        greater than the limit, or an empty list if an error occurs.
    """
    try:
        if not isinstance(limit, (int, float)):
            raise TypeError("Wrong input type")
        arr = []
        for x in bmi:
            if not isinstance(x, (int, float)):
                raise TypeError("Wrong input type")
            arr.append(x > limit)
        return arr
    except BaseException as e:
        print("Error applying limit", e)
        return []
