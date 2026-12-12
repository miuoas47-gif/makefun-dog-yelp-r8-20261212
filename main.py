#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You.

Prints exactly one line: a dog's Yelp review of its human, star rating
up front, one precise household grievance (the doorbell shift), the
food-and-couch reasons it stays, and a dry sign-off. The same line is
written to output.txt inside MAKEFUN_OUTPUT_DIR (default '.').
"""

import os
import stat

REVIEW = (
    "★★☆☆☆ Management hits snooze 4 times, then acts betrayed when I "
    "bark at the 7:03 doorbell I was hired to guard; dinner's warm, "
    "the couch is mine after 9 — wouldn't rebook, but I already live here."
)

MAX_CHARS = 199


def validate(review: str) -> str:
    """Return the review unchanged, or raise if it breaks the brief."""
    if "\n" in review or "\r" in review:
        raise ValueError("review must be a single line")
    if not review.strip():
        raise ValueError("review must not be empty")
    if len(review) > MAX_CHARS:
        raise ValueError(f"review is {len(review)} chars, over {MAX_CHARS}")
    rating, _, _ = review.partition(" ")
    if len(rating) != 5 or set(rating) - {"★", "☆"}:
        raise ValueError("review must open with a five-star rating")
    if "★" not in rating:
        raise ValueError("rating must award at least one filled star")
    return review


def main() -> int:
    review = validate(REVIEW)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "output.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(review + "\n")
    os.chmod(output_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(review)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
