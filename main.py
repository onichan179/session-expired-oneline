#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes exactly one line (152 characters) to /output/entry.txt:
the 'your session has expired, please log in again' notice,
rewritten as funny and as painful as possible.
"""

import os

LINE = (
    "Your session has expired. Please log in again \u2014 your password "
    "survived, your patience didn't, and the page you were on has "
    "already moved on without you."
)

def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
