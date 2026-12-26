#!/usr/bin/env python3
"""Write the one-line entry for the make.fun bounty: Battery at 12 Percent: The Funniest One-Line Excuse."""

import os
from pathlib import Path

ENTRY = 'I had 12 percent, a maps app, and a man filming a sunset in 4K; something had to give, and it was not going to be the sunset.'
LIMIT = 200


def validate(entry):
    if not entry or entry.strip() != entry:
        raise ValueError("entry must be non-empty without surrounding whitespace")
    if len(entry) > LIMIT:
        raise ValueError("entry exceeds the character limit")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be one line")
    if sum(entry.count(m) for m in ".!?") != 1 or not entry.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main():
    validate(ENTRY)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
