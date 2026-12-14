#!/usr/bin/env python3
"""One original funny line about daily life with AI assistants."""

import os

LINE = "I told my AI I was heartbroken; it opened ticket #404: 'Your feelings are important to us. Please hold.'"


def main() -> None:
    output = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output), exist_ok=True)
        with open(output, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
