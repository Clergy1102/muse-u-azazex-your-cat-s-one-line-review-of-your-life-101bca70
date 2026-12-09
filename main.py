#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes a single line (1-199 characters): the review a cat would write about
its human's life choices, in the cat's own voice.

The joke: the human trades their best hours for money, then spends the money
trying to buy those hours back, while the cat naps for free and treats the
paycheck as an audition fee for its affection. Career, hours and money, all
judged by feline priorities; the turn lands on the last clause.
"""

import os

ENTRY_TEXT = (
    "You trade your best hours for money, then pay to buy them back. "
    "I nap for free\u2014and you spend your paycheck auditioning for my affection."
)

MAX_CHARS = 199


def main() -> None:
    text = ENTRY_TEXT
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file must be exactly the entry text, so the
    # gate counts the line alone.
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(path)


if __name__ == "__main__":
    main()
