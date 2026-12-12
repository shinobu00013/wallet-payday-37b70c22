#!/usr/bin/env python3
"""One honest line from a wallet, the day after payday."""

import os

LINE = (
    "I held your whole salary Friday; by Saturday the $286 dentist, "
    "a $45 replacement umbrella (the train kept the first), and a $19.99 "
    "meditation-app renewal had me down to carrying receipts."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
