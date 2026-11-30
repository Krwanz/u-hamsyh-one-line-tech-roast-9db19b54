#!/usr/bin/env python3
"""One-Line Tech Roast — writes a single roast line to /output/entry.txt."""

import os

LINE = "The AI answered in half a second, with the total confidence of something that has never once checked its work \u2014 and it hadn't."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
