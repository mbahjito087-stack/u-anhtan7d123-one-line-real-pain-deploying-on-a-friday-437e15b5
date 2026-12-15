#!/usr/bin/env python3
"""One original line about the real pain of deploying on a Friday."""
import os

TEXT = "Deploying on Friday turns 'See you Monday!' into 'See you in the incident channel in twenty minutes.'"


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open(os.path.join("/output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(TEXT + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
