#!/usr/bin/env python3
"""One-sentence Moon restaurant review for make.fun.

Writes exactly one sentence to /output/entry.txt when run by the
program/v1 harness, and to ./output/entry.txt for local tests.

The review: a two-star verdict from a diner who paid a premium for the
table beside Armstrong's footprint, only for the waiter to set the bread
plate on the footprint because the premium table was too small.
"""

import os

ENTRY = (
    "Two stars: I paid $250 extra for the table beside Armstrong's "
    "footprint, and the waiter set my bread plate on it because our "
    "table was too small."
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
