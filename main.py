#!/usr/bin/env python3
"""Write the one-line entry for make.fun's Last Slice, One Line bounty."""

from pathlib import Path


def main() -> None:
    source = Path(__file__).with_name("entry.txt")
    line = source.read_text(encoding="utf-8").strip()
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
