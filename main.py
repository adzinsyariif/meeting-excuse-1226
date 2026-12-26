#!/usr/bin/env python3
"""Writes one funny excuse for dozing off in a meeting to /output/entry.txt."""

import os

LINE = "Sorry, I wasn't asleep — I was buffering. This meeting's been loading since Tuesday, so please don't refresh me, I'll lose my place."


def main() -> None:
    script_dir = os.path.dirname(os.path.abspath(__file__))
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        output_dir = os.path.join(script_dir, "output")
        os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
