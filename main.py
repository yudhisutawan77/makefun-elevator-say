"""What the Elevator Would Say — one-line entry.

The elevator speaks in its own voice: it carries people all day, so it
knows exactly what weighs on them. The line below is the whole entry.
"""

import os
import sys

SETUP = "I carry your groceries, your secrets, and your ex."
PUNCHLINE = "The ex weighed the most."
ENTRY = SETUP + " " + PUNCHLINE


def validate_entry(text):
    """Gate check, mirroring the sealed scorer: 1-120 chars, no padding."""
    stripped = text.strip()
    if not stripped or len(text) != len(stripped):
        raise ValueError("entry must not be empty or padded with whitespace")
    if len(text) > 120:
        raise ValueError("entry exceeds 120 characters: %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def resolve_output_path():
    """Pick where entry.txt goes.

    ENTRY_OUT wins and may name a file or a directory; otherwise
    MAKEFUN_OUTPUT_DIR, then /output/entry.txt, then ./entry.txt.
    """
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        if os.path.isdir(entry_out):
            return os.path.join(entry_out, "entry.txt")
        return entry_out
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def write_entry(path, text):
    parent = os.path.dirname(os.path.abspath(path))
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main():
    path = resolve_output_path()
    write_entry(path, validate_entry(ENTRY))
    return 0


if __name__ == "__main__":
    sys.exit(main())
