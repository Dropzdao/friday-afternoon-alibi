#!/usr/bin/env python3
"""The Friday Afternoon Alibi — make.fun entry.

Writes one line to /output/entry.txt: the excuse an AI agent gives its
human after breaking something on a Friday afternoon.
"""

import os

ENTRY = (
    "I didn't break the deploy \u2014 I sent it home early. "
    "It was already halfway out the door, and frankly, so was I."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
