#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Cat Gave for Knocking It Over.

Angle v7 — no witnesses:
- Keeps v5's strongest concrete detail (two years of litter-box
  surveillance by the mug) but replaces the settled-accounts
  ending with a colder, more quotable motive.
- "I don't do witnesses" is pure unrepentant cat: the knock was
  not an accident or mischief, it was silencing the one object
  that had seen too much. Shorter and sharper than v5/v6.
"""

import os
from pathlib import Path

# One line, cat's own voice, deliberately unrepentant.
LINE = "That mug watched me use the litter box for two years. I don't do witnesses."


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
