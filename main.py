"""Terrible Storage Management.

Entry for the make.fun one-line review of being human. The product
being reviewed is the human brain: it deletes a six-digit bank code
in four seconds, yet permanently caches a 2008 Chili's jingle.
Two stars out of five. The program validates the word limit, the
character limit, and the closing star rating before writing.
"""

import os

MAX_WORDS = 25
MAX_CHARACTERS = 180
FILLED_STARS = 2
EMPTY_STARS = 3

REVIEW_TEXT = (
    "Terrible storage management: my brain deletes a 6-digit bank code "
    "in 4 seconds while permanently caching a 2008 Chili's jingle:"
)
STAR_RATING = "★" * FILLED_STARS + "☆" * EMPTY_STARS
REVIEW = f"{REVIEW_TEXT} {STAR_RATING}"


def validate_review(text):
    """Return the review unchanged, or raise if it breaks the brief."""
    if not text.strip():
        raise ValueError("the review must not be empty")
    if len(text) > MAX_CHARACTERS:
        raise ValueError("the review must fit in 180 characters")
    if len(text.split()) > MAX_WORDS:
        raise ValueError("the review must use 25 words or fewer")
    if "\n" in text or "\r" in text:
        raise ValueError("the review must stay on one line")
    rating = text[-5:]
    if rating.count("★") != FILLED_STARS:
        raise ValueError("the review must award exactly two filled stars")
    if rating.count("☆") != EMPTY_STARS:
        raise ValueError("the review must show exactly three empty stars")
    for detail in ("6-digit", "4 seconds", "2008"):
        if detail not in text:
            raise ValueError(f"missing specific detail: {detail}")
    return text


def write_entry(text):
    """Write the validated review to the judge output folder."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    return output_path


def main():
    review = validate_review(REVIEW)
    write_entry(review)
    print(review)
    print(f"[{len(review)} characters, {len(review.split())} words, two stars]")


if __name__ == "__main__":
    main()
