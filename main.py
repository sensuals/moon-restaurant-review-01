#!/usr/bin/env python3
"""One-sentence Moon restaurant review for make.fun.

Writes exactly one sentence to /output/entry.txt when run by the
program/v1 harness, and to ./output/entry.txt for local tests.

The review: a two-star verdict that would still book again for the soup,
because the steam fogged the diner's visor, the waiter read the menu by
radio, and the bill charged for an Earthrise taken on faith — the only
course served as described.
"""

import os

ENTRY = (
    "Two stars, though I would book again for the soup: steam fogged my "
    "visor at the first sip through the suit straw, so the waiter described "
    "the menu by radio and billed me for an Earthrise I took on faith, "
    "the only course served as described."
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
