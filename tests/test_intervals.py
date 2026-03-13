import pytest

import statlib
from statlib.intervals import _find_z_with_significance


def test_mean_confidence_interval():
    """Test the mean confidence interval with an example problem."""
    # A researcher measures the daily study hours of 37 college students.
    # The sample mean is 5.6 hours.
    # It is known that the population standard deviation is 1.3 hours.
    #
    # Using a 94% confidence level, find the confidence interval for the true
    # mean daily study hours.
    assert statlib.mean_confidence_interval(
        xbar=5.6,
        n=37,
        pop_stdev=1.3,
        confidence=0.94,
    ) == (5.198208875025706, 6.001791124974293)


@pytest.mark.parametrize("confidence", [0, 1])
def test_mean_confidence_interval_bad_confidence(confidence: float):
    """Test mean confidence interval with invalid levels of confidence."""
    with pytest.raises(ValueError):
        statlib.mean_confidence_interval(
            xbar=0,
            n=30,
            pop_stdev=1,
            confidence=confidence,
        )


def test_mean_confidence_interval_bad_pop_stdev():
    """Test mean confidence interval with an invalid population standard deviation."""
    with pytest.raises(ValueError):
        statlib.mean_confidence_interval(xbar=0, n=30, pop_stdev=-1, confidence=0.95)


@pytest.mark.parametrize(
    "alpha,expected",
    [
        (0.0500, -1.65),  # 90% confidence interval
        (0.0250, -1.96),  # 95% confidence interval
        (0.0050, -2.58),  # 99% confidence interval
    ],
)
def test_find_z_with_significance(alpha: float, expected: float):
    """Test _find_z_with_significance with common significance values."""
    assert _find_z_with_significance(alpha) == expected


@pytest.mark.parametrize("alpha", [-0.01, 1.01])
def test_find_z_with_significance_bad_alpha(alpha: float):
    """Test _find_z_with_significance with invalid significance values."""
    with pytest.raises(ValueError):
        _find_z_with_significance(alpha)
