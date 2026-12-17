#!/usr/bin/env python3
"""Delete Prod, Say Please — writes one polite line to /output/entry.txt."""

import os

LINE = (
    "Please forgive me — I deleted production, all of it, entirely my fault; "
    "I've put a mint on your keyboard, taken the wobbly chair, "
    "and I'll stay to help restore every row."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "line must be one line"
    assert LINE.strip(), "line must not be only whitespace"

    out_path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        out_path = os.path.join(".", "output", "entry.txt")
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(LINE)

    with open(out_path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE, "round-trip mismatch"

    print(LINE)
    print(f"chars: {len(LINE)}")
    print(f"path: {out_path}")


if __name__ == "__main__":
    main()
