#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review — make.fun entry.

Deterministically writes a single-sentence restaurant review of the Moon,
as if the diner had just eaten there, to /output/entry.txt.

No input, no network, no randomness, no environment reads: the sentence is
a fixed literal below, so every run produces byte-identical output.
"""

import os

SENTENCE = (
    "Four stars for the Moon\u2019s only restaurant: the Earthrise dining room "
    "is breathtaking in the literal sense \u2014 there is no air \u2014 so dinner "
    "comes through a helmet straw, the bill charges by the oxygen, "
    "and you should still book it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the file is exactly the sentence, nothing else.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
