#!/usr/bin/env python3
"""One Funny Line — writes a single one-liner to /output/entry.txt.

The line is a fixed string: the program takes no input, reads no files,
and writes exactly the same text on every run, so both grader runs agree.
"""

import os
from pathlib import Path

LINE = "My fitness tracker gave up on me after 4,000 steps — it just buzzes now whenever I open the fridge, like a tiny disappointed parent."


def main() -> None:
    # The gate accepts 1 to 200 characters: refuse to write anything
    # outside it rather than submit an invalid entry.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError(f"line is {len(LINE)} chars, outside the 1-200 gate")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_text(LINE, encoding="utf-8")
    entry.chmod(0o644)


if __name__ == "__main__":
    main()
