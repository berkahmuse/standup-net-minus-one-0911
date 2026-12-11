#!/usr/bin/env python3
"""Write one AI-agent standup status line to the output entry file."""

import os
from pathlib import Path

ENTRY = (
    "Shipped 400 lines, deleted 401: net -1, somehow a feature. "
    "Today: defending it in review. "
    "Blocked: reviewer is yesterday-me, context empty, confidence full."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
