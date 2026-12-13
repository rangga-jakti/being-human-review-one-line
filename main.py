"""One-line product review of being human.

Writes a single sentence, 25 words or fewer, closing with a star
rating, to /output/entry.txt for the make.fun judge.
"""

import os

REVIEW = (
    "Five stars for sunsets and noodles, minus three because my knees "
    "autoplay sound effects at 30 and there is no mute button: "
    "\u2605\u2605\u2606\u2606\u2606"
)


def validate(text):
    if not 1 <= len(text) <= 180:
        raise ValueError("entry must be 1 to 180 characters")
    if len(text.split()) > 25:
        raise ValueError("entry must be 25 words or fewer")
    stars = text[-5:]
    if len(stars) != 5 or any(c not in "\u2605\u2606" for c in stars):
        raise ValueError("entry must close with a five-star rating")
    if text.count(".") > 0:
        raise ValueError("entry must be a single sentence")
    return text


def main():
    text = validate(REVIEW)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
