#!/usr/bin/env python3
"""Write the bathroom-mirror sticky note to /output/entry.txt.

The note is fixed text: one warm, teasing line for whoever finds it
on the mirror first thing in the morning.
"""

import os

NOTE = (
    "Morning, gorgeous — that toothpaste blob on your chin is trying "
    "its best. Coffee's downstairs, judgment isn't. Go get 'em."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(NOTE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
