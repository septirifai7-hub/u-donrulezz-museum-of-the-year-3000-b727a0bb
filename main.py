#!/usr/bin/env python3
"""Entry for make.fun bounty "Museum of the Year 3000".

The gate is strict and small: the program must write exactly one
line, 1 to 200 characters, as UTF-8 text to entry.txt in the output
directory, with no trailing newline and nothing else. The judge then
compares that line pairwise against the other entries and picks the
funnier museum label a museum in the year 3000 puts beside an
ordinary object from today.

The humour has to come from the year 3000 misreading the object:
the label must read like a real museum label, short, straight-faced
and confident, saying something true and absurd about what the thing
was for. So this program does one thing only: it holds the label as
a constant, checks it against the gate before writing anything, and
writes it byte-for-byte. If the label ever drifted outside the gate,
the program fails loudly instead of producing an invalid entry.
"""

import os
import sys
from pathlib import Path

# One museum label from the year 3000: a phone charger, misread a
# thousand years on as a sacred cord for feeding pocket gods, one of
# which was buried with its owner in nearly every excavated bedroom.
ENTRY = (
    "Phone charger (c. 2025): sacred cord our ancestors used to feed "
    "their pocket gods; one was buried with its owner in 98% of "
    "excavated bedrooms."
)

MAX_CHARS = 200


def validate(text: str) -> None:
    """Enforce the gate: 1-200 characters, not only whitespace."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip()
    try:
        validate(text)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    # write_text writes exactly these bytes: no trailing newline added.
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(f"wrote entry.txt ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
