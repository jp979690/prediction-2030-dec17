#!/usr/bin/env python3
# Revision: gate limits re-checked before submission.
"""Entry for The Funniest 2030 Prediction in One Line."""

import os

TEXT = "In 2030, your fridge will judge your leftovers, your car will apologize for traffic, and grandma will still beat everyone at video calls."

assert len(TEXT) + 1 <= 150


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
