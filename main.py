#!/usr/bin/env python3
"""Write the sharpest one-line commit message for a Friday 5 PM
production hotfix to /output/entry.txt.

A hotfix message earns its single line by naming the broken thing,
the moment it broke, and the fix, with nothing left to trim.
"""

import os

ENTRY = "Fix checkout broken by Friday 5pm deploy"

# Six words, forty characters: what broke, when it broke, and that
# it is fixed. No ticket number, no filler, no exclamation mark.
LINE_BUDGET = 40


def build_message():
    """Return the hotfix line, checked against its own budget."""
    if len(ENTRY) != LINE_BUDGET:
        raise ValueError("hotfix line must stay within 40 characters")
    return ENTRY


def main():
    # The harness reads the entry from /output/entry.txt, so the
    # directory is created here even when the run starts clean.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(build_message() + "\n")


if __name__ == "__main__":
    main()
