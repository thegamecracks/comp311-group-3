import math
from typing import Collection


def mean(values: Collection[float], /) -> float:
    """Return the mean of the given collection of values.

    :param values: The values to return the mean of.
    :raises ValueError: If zero elements are provided.

    """
    if not values:
        raise ValueError("zero elements provided")

    return sum(values) / len(values)


def pvariance(values: Collection[float], /, *, mu: float | None = None) -> float:
    """Return the population variance of the given collection of values.

    :param values: The population to return the variance of.
    :param mu: The population mean, if known.
    :raises ValueError: If zero elements are provided.

    """
    if mu is None:
        mu = mean(values)
    return sum((x - mu) ** 2 for x in values) / len(values)


def pstdev(values: Collection[float], /, *, mu: float | None = None) -> float:
    """Return the population standard deviation of the given collection of values.

    :param values: The population to return the standard deviation of.
    :param mu: The population mean, if known.
    :raises ValueError: If zero elements are provided.

    """
    return math.sqrt(pvariance(values, mu=mu))


def variance(values: Collection[float], /, *, xbar: float | None = None) -> float:
    """Return the sample variance of the given collection of values.

    :param values: The sample to return the variance of.
    :param xbar: The sample mean, if known.
    :raises ValueError: If zero elements are provided.

    """
    if xbar is None:
        xbar = mean(values)
    return sum((x - xbar) ** 2 for x in values) / (len(values) - 1)


def stdev(values: Collection[float], /, *, xbar: float | None = None) -> float:
    """Return the sample standard deviation of the given collection of values.

    :param values: The sample to return the standard deviation of.
    :param xbar: The sample mean, if known.
    :raises ValueError: If zero elements are provided.

    """
    return math.sqrt(variance(values, xbar=xbar))
