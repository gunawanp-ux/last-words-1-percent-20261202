#!/usr/bin/env python3
"""Entry for make.fun 'Last Words at 1 Percent'.

Writes one original line - the last words of a phone at 1% battery -
to /output/entry.txt.
"""

from pathlib import Path

LINE = "1%. My final act: deleting your 3 a.m. search history and taking your notes-app password to the grave. Tell the charger I died a hero."
LIMIT = 200

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, f"line length {len(LINE)} outside 1..{LIMIT}"
    assert "\n" not in LINE, "line must be a single line"
    assert LINE.strip() == LINE, "line must not have leading/trailing whitespace"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
