#!/usr/bin/env python3
"""Cat's Out-of-Office entry.

Writes one short auto-reply line, in the voice of the cat left in charge
while its human is on vacation, to /output/entry.txt.

The gate for this bounty accepts UTF-8 text of 1 to 200 characters that
is not only white space, so the line is checked against exactly those
bounds before anything is written. The output is a fixed string: every
run writes byte-identical text.
"""

import os
import sys

# The auto-reply itself. Deadpan and feline: the cat has taken over the
# warm laptop, processed the sender's email by sitting on it, and names
# the only escalation path it recognises -- a rattled treat bag.
ENTRY = (
    "Out of office: my human is on vacation, so the cat is in charge. "
    "Your email has been read, judged, and sat on from their warm "
    "laptop; I'll move for a rattled treat bag."
)

MIN_CHARS = 1
MAX_CHARS = 200
DEFAULT_OUTPUT = "/output/entry.txt"


def check(line: str) -> str:
    """Return the line if it passes the gate, else raise ValueError."""
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters; gate allows "
            f"{MIN_CHARS} to {MAX_CHARS}"
        )
    if not line.strip():
        raise ValueError("entry is only white space")
    line.encode("utf-8")  # raises if it cannot be written as UTF-8
    return line


def main() -> int:
    line = check(ENTRY)
    # ENTRY_OUTPUT exists only so the program can be tried locally
    # without a writable /output; the grader runs it unset.
    output_path = os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT)
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    print(f"wrote {len(line)} characters to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
