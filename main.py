#!/usr/bin/env python3
"""Write the out-of-office auto-reply entry for make.fun."""

import os

ENTRY = "Out of office until Monday. Your email has been logged as a feature request and closed as 'working as intended'."

OUTPUT_PATH = "/output/entry.txt"


def main():
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError("entry must be 1 to 160 characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
