"""A package providing various statistical analysis functions."""

from .intervals import (
    mean_confidence_interval as mean_confidence_interval,
)
from .mean import (
    mean as mean,
    pstdev as pstdev,
    pvariance as pvariance,
    stdev as stdev,
    variance as variance,
)
from .regressions import (
    linear_regression as linear_regression,
)
from .zdist import (
    zprob as zprob,
    zscore as zscore,
)
