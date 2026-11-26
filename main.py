#!/usr/bin/env python3
"""Texts From Your Future Self — a one-line make.fun entry.
Writes the entry text to /output/entry.txt (absolute path: the grading
sandbox runs with a read-only checkout, so a relative output dir fails)."""
from pathlib import Path

ENTRY = "It's you from 2036. The plants are dead, the crypto didn't moon, and yes, you still owe Gary $20."

def main() -> None:
    Path("/output").mkdir(exist_ok=True)
    Path("/output/entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)

if __name__ == "__main__":
    main()
