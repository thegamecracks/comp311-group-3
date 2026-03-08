from typing import Sequence


def linear_regression(x: Sequence[float], y: Sequence[float]) -> tuple[float, float]:
    """Calculate the line of best fit from x and y values on a scatterplot.

    :param x: The sequence of x values.
    :param y: The sequence of y values.
    :returns: A tuple in the format (slope, y_intercept).
    :raises ValueError: If zero points are passed, or length of x and y differ.
    :raises ZeroDivisionError: If all x values are 0.

    """
    if len(x) != len(y):
        raise ValueError(f"expected x/y of equal length, got {len(x) = }, {len(y) = }")
    elif len(x) < 1:
        raise ValueError(f"expected x/y of at least one, got {len(x) = }, {len(y) = }")

    n = len(x)
    sum_x = sum(x)
    sum_y = sum(y)
    sum_xy = sum(xi * yi for xi, yi in zip(x, y))
    sum_x2 = sum(xi**2 for xi in x)

    slope = (n * sum_xy - sum_x * sum_y) / (n * sum_x2 - sum_x**2)
    y_intercept = sum_y / n - slope * sum_x / n
    return slope, y_intercept
