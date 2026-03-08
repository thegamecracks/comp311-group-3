import pytest

import statlib


def test_zscore_mean_zero():
    """Ensure the zscore is equal to 0 when x matches the mean."""
    assert statlib.zscore(x=0, mean=0, stdev=1) == 0.0
    assert statlib.zscore(x=15, mean=15, stdev=5) == 0.0
    assert statlib.zscore(x=-35, mean=-35, stdev=3.14) == 0.0


def test_zscore_standard():
    """Ensure the zscore is equal to x - mean when stdev is 1,
    i.e. a standard normal distribution.
    """
    assert statlib.zscore(x=1, mean=0, stdev=1) == 1.0
    assert statlib.zscore(x=10, mean=5, stdev=1) == 10.0 - 5.0
    assert statlib.zscore(x=15, mean=35, stdev=1) == 15.0 - 35.0


def test_zscore_stdev_zero():
    """Ensure the zscore raises ZeroDivisionError with a stdev of 0."""
    with pytest.raises(ZeroDivisionError):
        statlib.zscore(x=0, mean=0, stdev=0)


@pytest.mark.parametrize(
    "z,expected",
    [
        (-3.49, 0.0002),
        (-2.58, 0.0049),  # 99% confidence interval
        (-1.96, 0.0250),  # 95% confidence interval
        (-1.65, 0.0495),  # 90% confidence interval
        (-0.01, 0.4960),
        (-0.0, 0.5000),
        (0.0, 0.5000),
        (0.01, 0.5040),
        (1.65, 0.9505),
        (1.96, 0.9750),
        (2.58, 0.9951),
        (3.49, 0.9998),
    ],
)
def test_zprob(z: float, expected: float):
    """Ensure the zprob function returns accurate results up to 4 decimal places."""
    assert round(statlib.zprob(z), 4) == expected
