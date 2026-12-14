#!/usr/bin/env python3
"""Write one honest excuse for missing a deadline.

The program is deterministic and uses only the standard library.  It
writes a single line to /output/entry.txt by default, or to the path
given as the first command-line argument.
"""

import os
import sys

ENTRY = (
    "Sorry, I treated Friday like a rumor until Thursday night, "
    "when it suddenly produced evidence."
)


def main() -> int:
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
