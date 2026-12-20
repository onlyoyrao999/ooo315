#!/usr/bin/env python3
"""Write one out-of-office auto-reply line to entry.txt."""
import os
from pathlib import Path

LINE = (
    "I'm out until Monday with no laptop and a neighbor feeding my "
    "sourdough starter; for emergencies, contact my manager — she lost the coin toss."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
