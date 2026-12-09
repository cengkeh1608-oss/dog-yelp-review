"""A Dog's One-Line Yelp Review — entry program.

Writes the dog's review to /output/entry.txt. The review rates the chef
who hid a pill in the cheese: the dog's nose and tongue caught the trick,
the cheese was eaten, the pill was left on the rug, and the verdict is
two stars with a warning that peanut butter comes next.
"""

import os

REVIEW = (
    "Two stars for the chef. He hid a pill in the cheese. "
    "I ate the cheese, left the pill on the rug, and made eye contact. "
    "He knows I know. He'll try peanut butter next."
)


def check_gate(text):
    """Mirror the competition gate: UTF-8 text, 1 to 200 characters."""
    if not 1 <= len(text) <= 200:
        raise ValueError("review length outside the 1-200 character gate")
    if "\n" in text or not text.strip():
        raise ValueError("review must be one non-empty line")


def main():
    check_gate(REVIEW)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
