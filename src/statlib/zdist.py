import math


def zscore(x: float, mean: float, stdev: float) -> float:
    """Return the z-score for an x value in a standard distribution defined
    by the given mean and standard deviation.
    """
    return (x - mean) / stdev


def zprob(z: float) -> float:
    """Return the area to the left in a standard normal distribution
    with the given z-score.

    This implementation is based on Dia (2023)'s approximation::

        https://en.wikipedia.org/wiki/Normal_distribution#Numerical_approximations_for_the_normal_cumulative_distribution_function_and_normal_quantile_function

    """
    if z < 0:
        return 1 - zprob(-z)

    return 1 - (
        (0.39894228040143268 / (z + 2.92678600515804815))
        * (
            (z**2 + 8.42742300458043240 * z + 18.38871225773938487)
            / (z**2 + 5.81582518933527391 * z + 8.97280659046817350)
        )
        * (
            (z**2 + 7.30756258553673541 * z + 18.25323235347346525)
            / (z**2 + 5.70347935898051437 * z + 10.27157061171363079)
        )
        * (
            (z**2 + 5.66479518878470765 * z + 18.61193318971775795)
            / (z**2 + 5.51862483025707963 * z + 12.72323261907760928)
        )
        * (
            (z**2 + 4.91396098895240075 * z + 24.14804072812762821)
            / (z**2 + 5.26184239579604207 * z + 16.88639562007936908)
        )
        * (
            (z**2 + 3.83362947800146179 * z + 11.61511226260603247)
            / (z**2 + 4.92081346632882033 * z + 24.12333774572479110)
        )
        * (math.e ** (-(z**2) / 2))
    )
