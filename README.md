# comp311-group-3

[![](https://img.shields.io/github/actions/workflow/status/thegamecracks/comp311-group-3/publish.yml?style=flat-square&logo=uv&label=build)](https://docs.astral.sh/uv/)
[![](https://img.shields.io/github/actions/workflow/status/thegamecracks/comp311-group-3/pytest.yml?style=flat-square&logo=pytest&label=tests)](https://docs.pytest.org/)
[![](https://img.shields.io/github/actions/workflow/status/thegamecracks/comp311-group-3/pyright-lint.yml?style=flat-square&label=pyright)](https://microsoft.github.io/pyright/#/)
[![](https://img.shields.io/github/actions/workflow/status/thegamecracks/comp311-group-3/ruff-check.yml?style=flat-square&logo=ruff&label=lints)](https://docs.astral.sh/ruff/)
[![](https://img.shields.io/github/actions/workflow/status/thegamecracks/comp311-group-3/ruff-format.yml?style=flat-square&logo=ruff&label=style)](https://docs.astral.sh/ruff/)

A demonstration of how to use [Pytest] for testing Python applications.

[Pytest]: https://docs.pytest.org/en/stable/

## Prerequisites

- [Python 3.11+](https://www.python.org/downloads/)

## Installation

1. Create a [virtual environment] and activate it:

   ```sh
           / $ python -m venv .venv       # Windows: py -m venv .venv
           / $ source .venv/bin/activate  # Windows: .venv\Scripts\activate
   (.venv) / $
   ```

2. Ensure the version of [pip] in the virtual environment is 25.1 or newer:

   ```sh
   (.venv) / $ python -m pip install "pip>=25.1"
   ```

3. Install the project in [editable mode] with development dependencies:

   ```sh
   (.venv) / $ pip install --group dev --editable .
   ```

[virtual environment]: https://docs.python.org/3/library/venv.html
[pip]: https://pip.pypa.io/en/stable/
[editable mode]: https://setuptools.pypa.io/en/latest/userguide/development_mode.html

## Usage

While your virtual environment is active, you can use statlib in an
interactive interpreter or a script:

```py
(.venv) / $ python
>>> import statlib
>>> values = [1, 1, 2, 3, 6, 7, 7, 8, 11, 14]
>>> statlib.mean(values)
6.0
>>> statlib.stdev(values)
4.346134936801766
>>> statlib.linear_regression(x=[0, 1, 2, 3], y=[5, 2, -1, -4])
(-3.0, 5.0)
>>> statlib.zprob(-1.65)
0.0494714680336481
>>> statlib.mean_confidence_interval(
...     xbar=statlib.mean(values),
...     n=len(values),
...     pop_stdev=4.0,
...     confidence=0.95,
... )
(3.5207743144279906, 8.47922568557201)
```

statlib also provides a simple command-line interface to generate z-tables:

```sh
(.venv) / $ python -m statlib.ztable
╭──────┬───────┬───────┬───────┬───────┬───────┬───────┬───────┬───────┬───────┬───────╮
│ z    │ .00   │ .01   │ .02   │ .03   │ .04   │ .05   │ .06   │ .07   │ .08   │ .09   │
├──────┼───────┼───────┼───────┼───────┼───────┼───────┼───────┼───────┼───────┼───────┤
│ -3.4 │ .0003 │ .0003 │ .0003 │ .0003 │ .0003 │ .0003 │ .0003 │ .0003 │ .0003 │ .0002 │
│ -3.3 │ .0005 │ .0005 │ .0005 │ .0004 │ .0004 │ .0004 │ .0004 │ .0004 │ .0004 │ .0003 │
│ -3.2 │ .0007 │ .0007 │ .0006 │ .0006 │ .0006 │ .0006 │ .0006 │ .0005 │ .0005 │ .0005 │
│ -3.1 │ .0010 │ .0009 │ .0009 │ .0009 │ .0008 │ .0008 │ .0008 │ .0008 │ .0007 │ .0007 │
...
```

## Development

While installed in editable mode, changes to the source code under the src/
directory take effect after restarting your interpreter or re-running your scripts.

Your virtual environment should have Pytest installed as part of the
development dependencies. Example usage to run tests:

```py
(.venv) / $ pytest
======================== test session starts ========================
platform win32 -- Python 3.14.3, pytest-9.0.2, pluggy-1.6.0
rootdir: C:\Users\home\Documents\GitHub\comp311-group-3
configfile: pyproject.toml
collected 50 items

tests\test_intervals.py .........                             [ 18%]
tests\test_mean.py .............                              [ 44%]
tests\test_regressions.py .......                             [ 58%]
tests\test_zdist.py ...............                           [ 88%]
tests\test_ztable.py ......                                   [100%]

======================== 50 passed in 0.46s ========================
```

The development depenendencies also include [Coverage.py].
While not directly related to Pytest, you can use it to produce
code coverage metrics of the test suite:

```py
(.venv) / $ coverage run -m pytest
======================== test session starts ========================
...
(.venv) / $ coverage html
Wrote HTML report to htmlcov/index.html
```

![](/docs/images/coverage.png)

[Coverage.py]: https://coverage.readthedocs.io/en/7.13.4/

## Other tips

If you're using an IDE like PyCharm or VSCode with the Python extension,
your IDE can manage the virtual environment for you, such as auto-activating
the virtual environment before running tests.

If your dependencies break for any reason, you can delete the `.venv` directory
and follow the above steps to re-create it.

## License

This project is written under the [MIT](/LICENSE) license.
