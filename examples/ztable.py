"""Generate a negative and positive z-table using the zprob() function."""

# /// script
# dependencies = ["rich>=14.3.3"]
# ///

from collections import defaultdict

from rich.console import Console
from rich.table import Table

from statlib import zprob

console = Console()


def main() -> None:
    ztable_neg = Table("z", *(f".{i:02d}" for i in range(10)))
    ztable_pos = Table("z", *(f".{i:02d}" for i in range(10)))

    values: dict[str, list[str]] = defaultdict(list)
    for sign in (-1, 1):
        for i in range(350):
            z = i / 100 * sign
            key = format(z, " .2f")[:-1]
            cell = format(zprob(z), ".4f").lstrip("0")
            values[key].append(cell)

    for key, row in sorted(values.items(), key=lambda t: float(t[0])):
        if key[0] == "-":
            ztable_neg.add_row(key, *row)
        else:
            ztable_pos.add_row(key, *row)

    console.print(ztable_neg)
    console.print(ztable_pos)


if __name__ == "__main__":
    main()
