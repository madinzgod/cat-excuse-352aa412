#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Cat Gave for Knocking It Over.

Angle v9 — the late fee:
- Fresh motive instead of v7's witnesses: feline starvation
  drama over a concrete eleven whole minutes beside an empty
  bowl, which every cat owner recognises instantly.
- The twist reframes the knock as a bill being settled — the
  mug did not fall, it paid. No apology, no accident, just a
  creditor collecting. Shorter, sharper and more quotable
  than v7, with the concrete detail doing the setup work.
"""

import os
from pathlib import Path

# One line, cat's own voice, deliberately unrepentant.
LINE = "I starved for eleven whole minutes beside an empty bowl. The mug paid the late fee."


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
