"""Generate a negative and/or positive z-table. Requires the rich package."""

from __future__ import annotations

import argparse
import sys
from collections import defaultdict
from typing import TYPE_CHECKING, Literal

from .zdist import zprob

if TYPE_CHECKING:
    from rich.console import Console


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    mode_group = parser.add_mutually_exclusive_group()
    mode_group.add_argument(
        "-n",
        "--negative",
        action="store_const",
        const="negative",
        dest="mode",
        help="generate a negative z-table only",
    )
    mode_group.add_argument(
        "-p",
        "--positive",
        action="store_const",
        const="positive",
        dest="mode",
        help="generate a positive z-table only",
    )
    parser.set_defaults(mode="both")

    args = parser.parse_args()

    try:
        console = create_rich_console()
    except ModuleNotFoundError:
        sys.exit("ztable requires rich package to be installed")

    if args.mode == "both":
        print_ztable(console, sign=-1)
        print_ztable(console, sign=+1)
    elif args.mode == "negative":
        print_ztable(console, sign=-1)
    elif args.mode == "positive":
        print_ztable(console, sign=+1)
    else:
        raise RuntimeError(f"unexpected mode {args.mode}")  # pragma: no cover


def create_rich_console() -> Console:
    from rich.console import Console

    return Console()


def print_ztable(console: Console, *, sign: Literal[-1, +1]) -> None:
    from rich import box
    from rich.table import Table

    ztable = Table(box=box.ROUNDED)

    ztable.add_column("z")
    for i in range(10):
        ztable.add_column(f".{i:02d}")

    values: dict[str, list[str]] = defaultdict(list)
    for i in range(350):
        z = i / 100 * sign
        key = format(z, " .2f")[:-1]
        cell = format(zprob(z), ".4f").lstrip("0")
        values[key].append(cell)

    for key, row in sorted(values.items(), key=lambda t: float(t[0])):
        ztable.add_row(key, *row)

    console.print(ztable)


if __name__ == "__main__":
    main()
