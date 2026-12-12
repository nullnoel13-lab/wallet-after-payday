#!/usr/bin/env python3
"""Write the wallet's one honest line to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Day after payday, I had $99.18 after rent—until your $95 "
    "Trader Joe's run for flowers, fancy cheese, and no dinner."
)


def output_dir() -> Path:
    override = os.environ.get("OUTPUT_DIR")
    if override:
        return Path(override)
    return Path("/output")


def validate(line: str) -> None:
    if not 1 <= len(line) <= 200 or not line.strip() or "\n" in line:
        raise ValueError(f"entry must be one line of 1-200 characters, got {len(line)}")


def write_entry(directory: Path) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    return target


def main() -> None:
    validate(LINE)

    try:
        write_entry(output_dir())
    except OSError:
        if os.environ.get("OUTPUT_DIR"):
            raise
        write_entry(Path("./output"))

    print(LINE)


if __name__ == "__main__":
    main()
