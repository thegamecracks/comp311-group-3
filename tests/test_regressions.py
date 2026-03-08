import pytest

import statlib


def test_linear_regression_ascending():
    """Ensure that linear regression is correct for x = (0, 1, 2), y = (0, 1, 2)."""
    assert statlib.linear_regression(x=(0, 1, 2), y=(0, 1, 2)) == (1.0, 0.0)


def test_linear_regression_descending():
    """Ensure that linear regression is correct for x = (0, 1, 2), y = (1, -1, -3)."""
    assert statlib.linear_regression(x=(0, 1, 2), y=(1, -1, -3)) == (-2.0, 1.0)


def test_linear_regression_horizontal():
    """Ensure that linear regression is correct for x = (0, 1, 2), y = (0, 0, 0)."""
    assert statlib.linear_regression(x=(0, 1, 2), y=(0, 0, 0)) == (0.0, 0.0)


def test_linear_regression_sequences():
    """Ensure that linear regression works on different types of sequences."""
    # Lists
    assert statlib.linear_regression(x=[1, 2, 3], y=[1, 2, 3]) == (1.0, 0.0)
    # Tuples
    assert statlib.linear_regression(x=(1, 2, 3), y=(1, 2, 3)) == (1.0, 0.0)
    # Ranges
    assert statlib.linear_regression(x=range(100), y=range(100)) == (1.0, 0.0)


def test_linear_regression_unequal_points():
    """Ensure that linear regression raises ValueError with differing lengths of x and y."""
    with pytest.raises(ValueError):
        statlib.linear_regression(x=[1, 2, 3], y=[1, 2])


def test_linear_regression_no_points():
    """Ensure that linear regression raises ValueError with no values."""
    with pytest.raises(ValueError):
        statlib.linear_regression(x=[], y=[])


def test_linear_regression_zero_divisor():
    """Ensure that linear regression raises ZeroDivisionError if x is only 0."""
    with pytest.raises(ZeroDivisionError):
        statlib.linear_regression(x=(0, 0, 0), y=(1, 2, 3))
