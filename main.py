#!/usr/bin/env python3
"""Write the one-line entry for make.fun's Last Slice, One Line bounty."""

from pathlib import Path

MAX_CHARS = 140
OUT_DIR = Path("/output")


def main() -> None:
    source = Path(__file__).with_name("entry.txt")
    line = source.read_text(encoding="utf-8").strip()
    if not line:
        raise SystemExit("entry.txt is empty")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"entry.txt is {len(line)} chars; limit is {MAX_CHARS}")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
