#!/usr/bin/env python3
"""Write Luis's one-line 3 a.m. refactor commit message entry.

Stdlib only. Writes exactly one line (no trailing newline) to the
output path given as argv[1] (default /output/entry.txt), creating
the parent directory itself. Deterministic: the same bytes every run.
"""

import os
import sys

LINE = (
    "refactor: moved the crash from 3 a.m. to 9 a.m., "
    "so at least now it happens when someone is awake to watch it."
)

# Byte-length tripwire: the entry is 110 chars / 110 bytes (all ASCII).
# If an edit or encoding swap changes the byte count, validation fails
# instead of silently changing the tie-break byte count.
EXPECTED_BYTES = 110


def validate(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(line) <= 160:
        raise ValueError("entry must be 1-160 characters")
    if not line.endswith("."):
        raise ValueError("entry must end with '.'")
    if not (
        line.startswith("refactor: ")
        and "3 a.m." in line
        and "9 a.m." in line
        and line.endswith("watch it.")
    ):
        raise ValueError(
            "entry must start with 'refactor: ', contain '3 a.m.' and "
            "'9 a.m.', and end with 'watch it.'"
        )
    if len(line.encode("utf-8")) != EXPECTED_BYTES:
        raise ValueError(
            "byte-length tripwire: expected %d bytes, got %d"
            % (EXPECTED_BYTES, len(line.encode("utf-8")))
        )


def main(argv) -> int:
    out = argv[1] if len(argv) > 1 else "/output/entry.txt"
    validate(LINE)
    data = LINE.encode("utf-8")
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "wb") as fh:
        fh.write(data)
    with open(out, "rb") as fh:
        written = fh.read()
    if written != data:
        raise ValueError("read-back verification failed: bytes differ")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
