#!/usr/bin/env python3
"""The One Reply That Ends Any Group-Chat Argument.

Writes one deadpan message to /output/entry.txt. The mechanism is
premise collapse: the person both sides are defending has already
left, gone to the pub, and sent photographic proof, so there is
nothing left to argue about and no reply that does not prove it.
"""
import os

ENTRY = (
    "Fun fact: the person you're both defending left 20 minutes ago. "
    "He's at the pub, two pints deep. He sent a photo."
)

MAX_CHARS = 280  # sealed gate: 1-280 characters of UTF-8 text
MAX_WORDS = 25  # judge brief: punchy within 25 words, zero filler


def validate(text):
    assert 1 <= len(text) <= MAX_CHARS, f"entry length {len(text)} out of range"
    assert text.strip(), "entry is whitespace only"
    assert len(text.split()) <= MAX_WORDS, "entry exceeds 25 words"


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
