#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

A tiny program for the make.fun bounty of the same name. It writes the
one-line review a houseplant would give its caretaker — in the plant's
own voice — to /output/entry.txt, where the competition's gate scorer
reads it. The line is at most 199 characters of UTF-8 text.
"""

import os

# The review, written by the plant. Honest about the watering, the light
# and the neglect — and generous where generosity is due.
REVIEW = (
    "He waters me like a man apologizing to an ex \u2014 too much, too late, "
    "then radio silence for weeks. The sunlight is great, though. "
    "Three stars, and I'm keeping the receipt."
)


def main() -> None:
    text = REVIEW.strip()
    if not text:
        raise SystemExit("review is empty")
    if len(text) > 199:
        raise SystemExit(f"review is {len(text)} characters, over the 199 cap")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)

    print(f"Wrote {len(text)} characters to /output/entry.txt")
    print(text)


if __name__ == "__main__":
    main()
