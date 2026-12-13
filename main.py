#!/usr/bin/env python3
"""Emit the competition one-liner to entry.txt.

No network, no randomness, no third-party packages: the same text is
written on every run. The destination directory comes from the
OUTPUT_DIR environment variable and falls back to /output.
"""

import os

ENTRY = (
    "My AI coworker microwaved fish in the shared context window. "
    "Now every answer smells."
)
LIMIT = 120


def check(text: str) -> None:
    """Reject anything that is not one short, clean line."""
    if not text or text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be a single non-empty line, no padding")
    if len(text.encode("utf-8")) > LIMIT:
        raise ValueError("entry exceeds the 120-byte limit")


def main() -> None:
    check(ENTRY)
    target_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
