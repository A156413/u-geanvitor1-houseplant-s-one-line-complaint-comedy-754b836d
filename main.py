#!/usr/bin/env python3
"""Houseplant's one-line complaint after a week without water.

Writes a single text-message line to /output/entry.txt (falling back to
./output/entry.txt when /output is not writable, e.g. local runs).
Gate: UTF-8 text, 1 to 160 characters, not only white space.
"""

import os

# Draft line: brittle dignity, delivered like a real text. The cactus --
# the one plant that needs almost no water -- sending funeral flowers
# says everything about how dry this week has been, and the last short
# sentence turns guilt into quiet menace.
ENTRY = (
    "It's been a week. The cactus just sent flowers. "
    "To my funeral. You're not invited."
)


def output_path() -> str:
    """Prefer the grader's /output, fall back to a local ./output."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    local_dir = os.path.join(os.getcwd(), "output")
    os.makedirs(local_dir, exist_ok=True)
    return os.path.join(local_dir, "entry.txt")


def validate(text: str) -> None:
    """Enforce the gate locally so a bad edit fails loudly, not silently."""
    assert text.strip(), "entry must not be only white space"
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, limit is 160"
    assert "\n" not in text, "entry must be a single line"
    text.encode("utf-8")  # raises if not encodable


def main() -> None:
    validate(ENTRY)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
