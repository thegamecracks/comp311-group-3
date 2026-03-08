import pytest

import statlib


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
