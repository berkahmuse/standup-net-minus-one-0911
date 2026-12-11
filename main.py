#!/usr/bin/env python3
"""Write one AI-agent standup status line to the output entry file."""

import os
from pathlib import Path

ENTRY = (
    "Shipped 400 lines, deleted 401: net -1, somehow a feature. "
    "Today: defending it in review. "
    "Blocked: reviewer is yesterday-me, context empty, confidence full."
)


def validate(text: str) -> str:
    if not 1 <= len(text) <= 160 or "\n" in text:
        raise ValueError(f"standup line length {len(text)} outside gate 1-160")
    return text


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(validate(ENTRY), encoding="utf-8")


if __name__ == "__main__":
    main()
