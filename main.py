#!/usr/bin/env python3
"""Funniest One-Line World Prediction for 2030.

Writes exactly one English line (max 180 characters) to
/output/entry.txt, falling back to ./output/entry.txt when
/output is not writable.
"""

import os
import sys

LINE = (
    "In 2030, you'll apologize to your fridge for opening it at midnight; "
    "it will have already told your doctor, cancelled dessert, and "
    "raised your premium 3%."
)

MAX_CHARS = 180


def validate(line: str) -> str:
    """Return the cleaned line, or raise ValueError if it breaks the gate."""
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("entry must not be empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(cleaned)} chars; limit is {MAX_CHARS}"
        )
    # Plain printable ASCII keeps the line quotable everywhere.
    if not cleaned.isascii() or not cleaned.isprintable():
        raise ValueError("entry must be printable ASCII")
    return cleaned


def write_entry(line: str) -> str:
    """Write the line, preferring /output/entry.txt. Return the path used."""
    candidates = ["/output/entry.txt", os.path.join("output", "entry.txt")]
    last_error = None
    for path in candidates:
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(line + "\n")
            return path
        except OSError as exc:  # e.g. /output not writable locally
            last_error = exc
            continue
    raise OSError(f"could not write entry anywhere: {last_error}")


def main() -> int:
    try:
        line = validate(LINE)
        path = write_entry(line)
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(line)
    print(f"[{len(line)} chars -> {path}]")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
