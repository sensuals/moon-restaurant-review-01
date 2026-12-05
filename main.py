#!/usr/bin/env python3
"""One-sentence Moon restaurant review for make.fun.

Writes exactly one sentence to /output/entry.txt when run by the
program/v1 harness, and to ./output/entry.txt for local tests.
"""

import os

ENTRY = (
    "The Moon served my soup in a sealed pouch, charged extra for the "
    "Earth-view window, and still earned a return booking for the silence "
    "between courses."
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
