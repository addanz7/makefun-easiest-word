"""Emit the chosen word for make.fun's "The Easiest Bounty in the World".

The word lives in word.txt next to this script. This program reads it,
strips any stray whitespace, and writes exactly that one word to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) while also printing it.
"""

import os


def load_word():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "word.txt"), encoding="utf-8") as handle:
        return handle.read().strip()


def emit(word):
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(word)
    print(word)


def main():
    word = load_word()
    if not word or len(word.split()) != 1 or len(word) > 280:
        raise ValueError("entry must be exactly one word of 1-280 characters")
    emit(word)


if __name__ == "__main__":
    main()
