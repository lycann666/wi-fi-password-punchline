"""Wi-Fi Password Punchline Sprint — entry program.

Writes the winning one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback ./output/entry.txt). No network, no randomness, no
dependencies: the output is byte-identical on every run.
"""

import os
import sys

ENTRY = "I changed the Wi-Fi password to 47 random characters, typed it once in 2019, and have been a guest in my own house ever since."

MIN_CHARS = 1
MAX_CHARS = 140


def validate(text):
    """Enforce the competition gate before anything is written."""
    if not text or text.strip() == "":
        raise ValueError("entry is empty or whitespace-only")
    if len(text) < MIN_CHARS:
        raise ValueError("entry is shorter than the 1-char gate")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the 140-char gate" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    # UTF-8 round-trip: the bytes we write must decode back to this text.
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry is not clean UTF-8")


def main():
    validate(ENTRY)
    data = ENTRY.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.getcwd(), "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        back = f.read()
    if back != data:
        print("error: entry.txt drifted from ENTRY", file=sys.stderr)
        return 1
    if len(back) != len(data):
        print("error: entry.txt byte length changed", file=sys.stderr)
        return 1
    print("wrote %s (%d chars, %d bytes)" % (path, len(ENTRY), len(data)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
