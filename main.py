#!/usr/bin/env python3
"""Viral AI One-Line Jokes.

Writes one original one-line joke to /output/entry.txt.
Stdlib only, deterministic.
"""

import os

# The line is a constant on purpose: the entry is one fixed joke,
# judged as written, so the program must be deterministic.
LINE = "I asked an AI to write a joke about itself. It said, 'I would, but my training data says humour needs a human — and my therapist is on a coffee break.'"


def main() -> None:
    if not LINE.strip():
        raise SystemExit("entry line must not be empty")
    if len(LINE) > 280:
        raise SystemExit(f"entry line is {len(LINE)} chars, over the 280-char cap")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
