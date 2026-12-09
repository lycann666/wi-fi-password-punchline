#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint — make.fun entry.

Writes one punchline text to ``entry.txt`` in the output directory
(``$MAKEFUN_OUTPUT_DIR`` when set, otherwise ``./output``).

No network, no randomness, no dependencies: the output is byte-identical
on every run.
"""

import os
import sys

ENTRY = (
    "I changed the Wi-Fi password to 47 random characters, "
    "typed it once in 2019, and have been a guest in my own house "
    "ever since."
)

MAX_LENGTH = 140


def validate(text):
    """Check the entry against the competition gate. Raise on failure."""
    encoded = text.encode("utf-8")
    if not text.strip():
        raise ValueError("entry is empty or whitespace-only")
    if len(text) > MAX_LENGTH:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), MAX_LENGTH)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(encoded) != len(text):
        # UTF-8 re-encode check: round-trip must be lossless.
        if encoded.decode("utf-8") != text:
            raise ValueError("entry is not valid UTF-8")
    return encoded


def main():
    encoded = validate(ENTRY)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "./output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    with open(path, "wb") as f:
        f.write(encoded)  # no trailing newline

    with open(path, "rb") as f:
        written = f.read()

    if written != encoded:
        print("ERROR: output drifted from ENTRY", file=sys.stderr)
        sys.exit(1)

    print("Wrote %s (%d characters)" % (path, len(ENTRY)))


if __name__ == "__main__":
    main()
