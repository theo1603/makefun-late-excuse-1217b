#!/usr/bin/env python3
"""Write one funny excuse for being late to work."""

import os

LINE = (
    "Sorry I'm late. My alarm and I are in couples therapy, "
    "and today we made progress — neither of us showed up."
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
