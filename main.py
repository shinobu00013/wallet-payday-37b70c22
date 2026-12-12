#!/usr/bin/env python3
"""One honest line from a wallet, the day after payday."""

import os

LINE = (
    "Yesterday at 9 a.m. I was a vault; by lunch, $412 brake pads, "
    "my sister's $60 'till Friday' loan from March, and a $7.40 airport "
    "coffee had demoted me to a loyalty-card holder with lint for savings."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
