# comp311-group-3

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

[virtual environment]: https://docs.python.org/3/library/venv.html
[pip]: https://pip.pypa.io/en/stable/
[editable mode]: https://setuptools.pypa.io/en/latest/userguide/development_mode.html

## Usage

You can now use the statlib package functions in an interactive interpreter
or in another script while your virtual environment is active:

```py
(.venv) / $ python
>>> import statlib
>>> statlib.mean([1, 2, 3])
2.0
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
collected 35 items

tests\test_intervals.py ....                                   [ 11%]
tests\test_mean.py .........                                   [ 37%]
tests\test_regressions.py .......                              [ 57%]
tests\test_zdist.py ...............                            [100%]

======================== 35 passed in 0.04s =========================
```

## Other tips

If you're using an IDE like PyCharm or VSCode with the Python extension, you may
use it to create and manage the virtual environment for you. At minimum, you should
configure it to auto-activate your virtual environment when running scripts.

If your dependencies break for any reason, you can delete the `.venv` directory
and follow the above steps to re-create it.
