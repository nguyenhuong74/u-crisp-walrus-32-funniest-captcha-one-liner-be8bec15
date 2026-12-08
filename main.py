"""Funniest CAPTCHA One-Liner — make.fun entry.

Writes exactly one line to /output/entry.txt: the single funniest
thing a CAPTCHA challenge could say to a human trying to prove
they are not a robot.

Deterministic: the same line, byte for byte, on every run.
Standard library only. No network, no randomness, no arguments.
"""

from __future__ import annotations

import hashlib
import os
import sys

# The one-liner. The CAPTCHA speaks, smug and unblinking: it has
# watched this human fail the crosswalks twice already, and it knows
# the staring contest is already over.
ENTRY_LINE = (
    "Click every square with a crosswalk \u2014 and no, staring at me "
    "won't make me blink first."
)

# The gate allows 1 to 200 characters. Keep the line comfortably
# inside it so no trimming is ever needed.
MAX_LENGTH = 200


def validate(line: str) -> None:
    """Check the line against the competition gate before writing."""
    if not line or line.isspace():
        raise ValueError("entry line must not be empty or only whitespace")
    if len(line) > MAX_LENGTH:
        raise ValueError(
            f"entry line is {len(line)} characters, over the {MAX_LENGTH} limit"
        )


def write_entry(output_path: str = "/output/entry.txt") -> str:
    """Write the one line to the output path, creating dirs as needed."""
    validate(ENTRY_LINE)
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_LINE + "\n")
    return output_path


def sha256_of(path: str) -> str:
    """Return the hex SHA-256 digest of a file's bytes."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    """Write the entry and report what was written."""
    path = write_entry()
    digest = sha256_of(path)
    print(f"wrote {len(ENTRY_LINE)} characters to {path}")
    print(f"sha256: {digest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
