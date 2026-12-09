#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — make.fun entry.

Writes one original one-liner about being lazy to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Deterministic: the same line on every run, no randomness, no network.
The line was picked from 24 original candidates by head-to-head scoring
(see dev/notes.md); only the winning line is output.
"""

import os
from pathlib import Path

LINE = "I tried quitting the couch cold turkey. I lasted eleven minutes, then relapsed — horizontally."


def _check(line: str) -> None:
    """Enforce the competition gate before writing anything."""
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")


def main() -> None:
    _check(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
