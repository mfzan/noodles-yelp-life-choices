#!/usr/bin/env python3
"""One pack of instant noodles reviews its owner's life choices.

The review is written in Yelp register: a star rating up front, one
specific detail from tonight (yesterday's coffee mug, the 2:17am boil,
the 9am deadline still unsaved), and a closing turn — the noodles are
supposed to be the emergency backup, yet they are the only plan this
person has actually carried out all week.
"""

import os

REVIEW = (
    "★☆☆☆☆ Boiled in yesterday's coffee mug at 2:17am, his 9am deadline "
    "still unsaved — he calls me emergency food, yet I'm the only plan "
    "he's executed all week."
)


def main() -> None:
    # The gate allows at most 199 characters on a single line; fail
    # loudly here rather than silently shipping an invalid review.
    assert "\n" not in REVIEW and 1 <= len(REVIEW) <= 199, len(REVIEW)
    os.makedirs("/output", exist_ok=True)
    target = "/output/entry.txt"
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")
    # The grader reads as an unprivileged user; make the file readable.
    # The /output directory itself is never chmodded — it is not ours.
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
