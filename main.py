#!/usr/bin/env python3
"""Write one funny excuse for being late to work to /output/entry.txt."""

import os

EXCUSE = (
    "My smart lock's 3 a.m. update trapped me on the balcony; "
    "I got back in by negotiating with my robot vacuum through the cat flap."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(EXCUSE + "\n")
    except OSError:
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(EXCUSE + "\n")
    print(EXCUSE)
    print(f"({len(EXCUSE)} characters, written to {path})")


if __name__ == "__main__":
    main()
