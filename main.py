"""A dog reviews the humans' secret-menu spelling trick.

The household stopped saying the magic word out loud and started
spelling it instead, as if a loyal customer who has memorised every
treat-bag crinkle in the building could not learn four letters. The
dog fetches the leash anyway, awards the walk full marks, and saves
the real verdict for the update at the end: the second secret word
is compromised too.
"""

import os

RATING = "★★★★★"
SECRET_MENU = "They spell W-A-L-K like a secret menu,"
RESPONSE = "so I fetch the leash myself."
VERDICT = "Five stars for the walk."
UPDATE = "Management update: I also know T-R-E-A-T."


def build_review() -> str:
    """Join the rating, the trick, the verdict and the update."""
    parts = (RATING, SECRET_MENU, RESPONSE, VERDICT, UPDATE)
    review = " ".join(parts)
    if not 1 <= len(review) <= 200:
        raise ValueError(f"review is {len(review)} characters, gate is 1-200")
    if "\n" in review or not review.strip():
        raise ValueError("review must be one non-blank line")
    return review


def publish(review: str) -> None:
    """Write the review where the grader reads it, nothing else."""
    os.makedirs("/output", exist_ok=True)
    target = os.path.join("/output", "entry.txt")
    with open(target, "w", encoding="utf-8") as sink:
        sink.write(review)


if __name__ == "__main__":
    publish(build_review())
