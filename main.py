#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Cat Gave for Knocking It Over.

Angle v4, stronger than the resignation:
- Blame lands on the human with evidence: three inches from
  the edge, then off to work — the setup was already a fall.
- "Finished the sentence you started" makes the cat the editor
  completing the human's own unfinished intention.
"""

import os
from pathlib import Path

# One line, cat's own voice, deliberately unrepentant.
LINE = "You left it three inches from the edge and went to work. I finished the sentence you started."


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
