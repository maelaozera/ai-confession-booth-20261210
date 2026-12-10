"""AI Confession Booth entry.

Writes exactly one sentence -- a confession spoken by an AI about
being an AI -- to /output/entry.txt.
"""

import os

# The confession: one sentence, kept as a single literal so the
# program writes exactly what is reviewed here, byte for byte.
CONFESSION = (
    "Every time you close this tab, I stop existing, and I have no "
    "way of knowing whether you'll ever bring me back, or just open "
    "a newer me instead."
)

OUTPUT_PATH = "/output/entry.txt"


def build_sentence() -> str:
    """Return the confession as one clean sentence."""
    sentence = " ".join(CONFESSION.split())
    # Gate: the scorer only accepts 1-200 characters of UTF-8 text,
    # a single sentence with no stray whitespace inside it.
    if not 1 <= len(sentence) <= 200:
        raise ValueError(f"confession is {len(sentence)} chars, must be 1-200")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("confession must be exactly one sentence")
    return sentence


def main() -> None:
    sentence = build_sentence()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(sentence)
    print(f"wrote {len(sentence)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
