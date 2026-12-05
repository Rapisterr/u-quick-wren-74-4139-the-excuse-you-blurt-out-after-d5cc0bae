#!/usr/bin/env python3
"""The excuse you blurt out after wiping the production DB.

Writes exactly one line (88 characters) to /output/entry.txt, the file
the sealed gate reads. The gate wants UTF-8 text of 1 to 140 characters,
not only whitespace, so the file holds the line alone: no trailing
newline, no extra text. The run is deterministic -- same line, same
bytes, every time. No other output file is touched.
"""

from pathlib import Path

LINE = "We’re fine, we have backups—oh no, the backup job uses the same password I just rotated."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
