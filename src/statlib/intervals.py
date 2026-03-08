import math
from typing import Collection

from .mean import mean
from .zdist import zprob


def mean_confidence_interval(
    *,
    xbar: float,
    n: int,
    pop_stdev: float,
    confidence: float,
) -> tuple[float, float]:
    """Return the mean confidence interval of the given sample mean,
    assuming the population is normally distributed.

    For populations not normally distributed, at least 30 values is recommended.

    :param xbar: The sample mean.
    :param n: The sample size.
    :param pop_stdev: The standard deviation of the population.
    :param confidence: The level of confidence in the range (0, 1).
    :returns: A tuple in the format (lower, upper).
    :raises ValueError: If confidence is out of range or pop_stdev is 0.

    """
    if not 0 < confidence < 1:
        raise ValueError(f"expected confidence between 0 and 1, got {confidence}")
    elif pop_stdev == 0:
        raise ValueError("pop_stdev cannot be 0")

    alpha = 1 - confidence
    half_alpha = alpha / 2

    z = _find_z_with_significance(half_alpha)
    error = abs(z) * pop_stdev / math.sqrt(n)

    return xbar - error, xbar + error


def _find_z_with_significance(alpha: float) -> float:
    if not 0 < alpha < 1:
        raise ValueError(f"expected alpha between 0 and 1, got {alpha}")

    # Calculate a pre-defined range of z-probabilities and return
    # z with the closest probability to our level of significance.
    last_diff, last_z = math.inf, math.inf
    for i in range(-349, 350):
        z = i / 100
        prob = round(zprob(z), 4)
        diff = abs(alpha - prob)
        if diff < last_diff:
            last_diff, last_z = diff, z
        elif diff > last_diff:
            break  # getting further away from our answer, we can stop here

    return last_z
