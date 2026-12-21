#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Cat Gave for Knocking It Over.

Angle, sharpened on revision:
- First read: a flat denial. "It fell." No apology, no panic.
- Twist: the cat promotes itself to the last honest witness, and
  demotes gravity to a clerk who has already filed the paperwork —
  so the case is closed before the human can even accuse.
- Concrete beats stock: no "testing physics", no "table started it";
  the bureaucratic paperwork image is the quotable hook.
"""

import os
from pathlib import Path

# One line, cat's own voice, deliberately unrepentant.
LINE = "It fell. I was merely the last honest thing to touch it before gravity filed the paperwork."


def write_entry() -> Path:
    """Write the single line to entry.txt under the output directory."""
    assert 1 <= len(LINE) <= 280, f"line must be 1-280 chars, got {len(LINE)}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    return entry_path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
