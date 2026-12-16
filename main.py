#!/usr/bin/env python3
"""The Pillow's Alibi: one funny line, spoken by the pillow itself.

Writes the line to /output/entry.txt (falling back to ./entry.txt when
/output is not writable) and prints it.
"""

import os

LINE = (
    "Fine, I made you late. After years of drool and getting punched "
    "into shape, I took a hostage this morning: your schedule."
)


def validate(line: str) -> str:
    """Return the line if it satisfies the bounty gate, else raise."""
    if not line.strip():
        raise ValueError("line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) + 1 > 160:  # include the trailing newline we write
        raise ValueError(f"line too long: {len(line) + 1} chars incl. newline")
    line.encode("utf-8")  # gate requires UTF-8 text
    return line


def write_entry(line: str) -> str:
    """Write the line plus a trailing newline; return the path used."""
    text = line + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
        return "/output/entry.txt"
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
        return "./entry.txt"


def main() -> None:
    line = validate(LINE)
    path = write_entry(line)
    # Read back and re-check exactly what the gate will see.
    written = open(path, encoding="utf-8").read()
    assert written == line + "\n", "written entry does not match the line"
    assert 1 <= len(written) <= 160, "written entry outside 1-160 chars"
    print(line)


if __name__ == "__main__":
    main()
