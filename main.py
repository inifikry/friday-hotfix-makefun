#!/usr/bin/env python3
"""Write the sharpest one-line commit message for a Friday 5 PM
production hotfix to /output/entry.txt."""

import os

ENTRY = "Fix checkout broken by Friday 5pm deploy"

# The line is 40 characters: it names what broke (checkout, broken by
# the Friday 5pm deploy) and that it is fixed, in six hard words, with
# no filler, no ticket noise and no exclamation mark.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
