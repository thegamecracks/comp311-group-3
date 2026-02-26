"""A package providing various statistical analysis functions."""

import math
from typing import Sequence


def mean(values: Sequence[float], /) -> float:
    """Return the mean of the given sequence of values.

    :param values: The values to return the mean of.

    """
    if not values:
        raise ValueError("zero elements provided")

    return sum(values) / len(values)


def pvariance(values: Sequence[float], /, *, mu: float | None = None) -> float:
    """Return the population variance of the given sequence of values.

    :param values: The population to return the variance of.
    :param mu: The population mean, if known.

    """
    if mu is None:
        mu = mean(values)
    return sum((x - mu) ** 2 for x in values) / len(values)


def pstdev(values: Sequence[float], /, *, mu: float | None = None) -> float:
    """Return the population standard deviation of the given sequence of values.

    :param values: The population to return the standard deviation of.
    :param mu: The population mean, if known.

    """
    return math.sqrt(pvariance(values, mu=mu))


def variance(values: Sequence[float], /, *, xbar: float | None = None) -> float:
    """Return the sample variance of the given sequence of values.

    :param values: The sample to return the variance of.
    :param xbar: The sample mean, if known.

    """
    if xbar is None:
        xbar = mean(values)
    return sum((x - xbar) ** 2 for x in values) / (len(values) - 1)


def stdev(values: Sequence[float], /, *, xbar: float | None = None) -> float:
    """Return the sample standard deviation of the given sequence of values.

    :param values: The sample to return the standard deviation of.
    :param xbar: The sample mean, if known.

    """
    return math.sqrt(variance(values, xbar=xbar))
