#!/usr/bin/env python3
"""One-sentence Moon restaurant review for make.fun.

Writes exactly one sentence to /output/entry.txt when run by the
program/v1 harness, and to ./output/entry.txt for local tests.

The review: a two-star verdict that would still book again for the soup,
because the steam fogged the diner's visor, the waiter read the tasting
menu by radio, and the bill charged full price for a view never seen.
"""

import os

ENTRY = (
    "Two stars, though I would book again for the soup: steam fogged my "
    "visor at the first sip through the suit straw, so the waiter described "
    "the tasting menu by radio and the bill charged full price for a view "
    "I never saw."
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
