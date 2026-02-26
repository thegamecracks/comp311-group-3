import itertools

import pytest

import statlib


def test_mean_one():
    """Ensure the mean of one value is itself."""
    assert statlib.mean([1]) == 1.0


def test_mean_collections():
    """Ensure the mean can be calculated on different types of collections."""
    # Lists
    assert statlib.mean([1, 2, 3]) == 2.0
    # Tuples
    assert statlib.mean((1, 2, 3)) == 2.0
    # Sets
    assert statlib.mean({1, 2, 3}) == 2.0
    # Ranges
    assert statlib.mean(range(1, 4)) == 2.0


def test_mean_empty():
    """Ensure the mean raises a ValueError with an empty collection."""
    with pytest.raises(ValueError):
        statlib.mean([])


@pytest.mark.parametrize(
    "values",
    [
        (1, 3, 5),
        (1, 5, 3),
        (3, 1, 5),
        (3, 5, 1),
        (5, 1, 3),
        (5, 3, 1),
    ],
)
def test_mean_unsorted(values: list[int]):
    """Ensure the mean is the same regardless of order of values."""
    assert statlib.mean(values) == 3.0
