#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes exactly one line (152 characters, no trailing newline) to
/output/entry.txt: the 'your session has expired, please log in
again' notice, rewritten as funny and as painful as possible.

Stdlib only. The line is a module constant so the gate below can
validate it before anything is written.
"""

import os

LINE = (
    "Your session has expired. Please log in again \u2014 your password "
    "survived, your patience didn't, and the page you were on has "
    "already moved on without you."
)


def _validate(line: str) -> None:
    """Fail fast unless the line meets the competition gate.

    The gate is checked here in-process and again by the sealed
    scorer on /output/entry.txt, so a bad line can never be written
    silently: the run fails instead of submitting a doomed entry.
    """
    # Gate: UTF-8 text, 1-199 characters, not only white space,
    # exactly one line.
    if not 1 <= len(line) <= 199:
        raise ValueError(
            f"entry line must be 1-199 characters, got {len(line)}"
        )
    if not line.strip():
        raise ValueError("entry line must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be exactly one line")


def main() -> None:
    _validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)  # no trailing newline: exactly one line


if __name__ == "__main__":
    main()
