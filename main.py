#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""One-Line Memecoin Pitch: Undo ($UNDO).

Writes the entry text -- an invented memecoin name plus one straight-faced
pitch sentence -- to /output/entry.txt. Stdlib only, no network, no input.
"""

from __future__ import annotations

import os
from pathlib import Path

ENTRY = (
    "Undo ($UNDO): the first memecoin with a working undo button, "
    "so you can un-buy the top, un-sell the bottom, and pretend "
    "the last cycle never happened."
)


def main() -> None:
    stripped = ENTRY.strip()
    if not stripped:
        raise ValueError("entry must not be empty or only whitespace")
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError(
            f"entry must be 1-160 characters, got {len(ENTRY)}"
        )
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY.encode('utf-8'))} bytes to {entry_path}")


if __name__ == "__main__":
    main()
