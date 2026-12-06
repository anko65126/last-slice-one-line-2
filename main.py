"""Last Slice, One Line — entry writer.

Writes one line, spoken by the last slice of pizza left in the box
that nobody took, to /output/entry.txt. Deterministic: the same bytes
on every run. No network, no randomness, standard library only.
"""

from __future__ import annotations

import sys
from pathlib import Path

# The line is kept as short clauses so the sentence stays readable
# while it is assembled. The voice is the slice itself: flat, specific
# about the night it spent in the box, and it gives up at the end.
FRAGMENTS = [
    "I have sat in this box since nine,",
    "listening to the fridge light buzz for everyone else,",
    "and I have decided the dog can have me first.",
]

MAX_CHARS = 140
DEFAULT_OUTPUT = "/output/entry.txt"


def build_line() -> str:
    joined = " ".join(part.strip() for part in FRAGMENTS)
    line = " ".join(joined.split())
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    return line


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    target = Path(args[0]) if args else Path(DEFAULT_OUTPUT)
    line = build_line()
    if not 1 <= len(line) <= MAX_CHARS:
        raise SystemExit(
            f"entry is {len(line)} chars, must be 1..{MAX_CHARS}"
        )
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
