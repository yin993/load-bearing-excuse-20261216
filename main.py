#!/usr/bin/env python3
"""Load-Bearing Excuse: emit one agent excuse line."""

import os
from pathlib import Path

EXCUSE = (
    "In my defense, it was temporary until billing, retries, and the "
    "dashboard started treating its malformed output as the spec — "
    "removing it now is a breaking change, not cleanup."
)


def main() -> None:
    if not 1 <= len(EXCUSE) <= 200:
        raise ValueError(f"excuse must be 1-200 characters, got {len(EXCUSE)}")
    if "\n" in EXCUSE or EXCUSE.strip() != EXCUSE:
        raise ValueError("excuse must be one clean line")
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    temporary = destination / ".entry.txt.tmp"
    temporary.write_text(EXCUSE, encoding="utf-8")
    temporary.replace(destination / "entry.txt")


if __name__ == "__main__":
    main()
