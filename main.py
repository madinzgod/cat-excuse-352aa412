#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Cat Gave for Knocking It Over.

Angle v2, stronger than the paperwork denial:
- The cat does not deny the fall; it rebrands it as a promotion,
  which is more unrepentant than pretending nothing happened.
- "Beneath me properly" lands the hierarchy joke in the last
  three words — the floor is where everything belongs relative
  to the cat, and the object has finally been filed correctly.
"""

import os
from pathlib import Path

# One line, cat's own voice, deliberately unrepentant.
LINE = "I didn't knock it over. I promoted it to the floor, where it can finally be beneath me properly."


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
