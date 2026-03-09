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

There is also a simple command-line interface to generate a z-table:

```sh
(.venv) / $ python -m statlib.ztable
┏━━━━━━┳━━━━━━━┳━━━━━━━┳━━━━━━━┳━━━━━━━┳━━━━━━━┳━━━━━━━┳━━━━━━━┳━━━━━━━┳━━━━━━━┳━━━━━━━┓
┃ z    ┃ .00   ┃ .01   ┃ .02   ┃ .03   ┃ .04   ┃ .05   ┃ .06   ┃ .07   ┃ .08   ┃ .09   ┃
┡━━━━━━╇━━━━━━━╇━━━━━━━╇━━━━━━━╇━━━━━━━╇━━━━━━━╇━━━━━━━╇━━━━━━━╇━━━━━━━╇━━━━━━━╇━━━━━━━┩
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
collected 40 items

tests\test_intervals.py ....                                   [ 10%]
tests\test_mean.py .........                                   [ 32%]
tests\test_regressions.py .......                              [ 50%]
tests\test_zdist.py ...............                            [ 87%]
tests\test_ztable.py .....                                     [100%]

======================== 40 passed in 0.25s =========================
```

## Other tips

If you're using an IDE like PyCharm or VSCode with the Python extension,
your IDE can manage the virtual environment for you, such as auto-activating
the virtual environment before running tests.

If your dependencies break for any reason, you can delete the `.venv` directory
and follow the above steps to re-create it.
