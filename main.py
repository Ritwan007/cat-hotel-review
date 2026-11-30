#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy.

Writes one line -- a cat's one-line hotel review of its human -- to
/output/entry.txt (or $ENTRY_OUTPUT when set, for local testing).

The line is validated after writing: UTF-8, 1-159 characters, a single
non-blank line, matching the competition gate.
"""

import os
import sys

LINE = "Valet parking is free, but the valet is a Roomba, and it keeps trying to park ME under the sofa."

def main():
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Gate self-check: re-read what was written and validate it.
    with open(out, encoding="utf-8") as f:
        text = f.read()
    ok = (
        1 <= len(text) <= 159
        and text.strip() != ""
        and "\n" not in text
    )
    if not ok or text != LINE:
        print(f"gate self-check failed: {len(text)} chars", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
