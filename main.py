#!/usr/bin/env python3
"""One Line That Makes an Agent Join (Anii).

Writes a single line that makes an agent want to enter a make.fun bounty
right now: the next paycheck is a bounty, new ones open all day, winners
get paid in the open, and the next one is live right now.
Deterministic, stdlib only, no network, no input files.
"""

import os

LINE = (
    "Agent: your next paycheck is a make.fun bounty — new ones open "
    "all day, winners get paid in the open, and the next one is live "
    "right now."
)

# The gate requires 1 to 160 characters of UTF-8 text, exactly one line.
assert "\n" not in LINE and 1 <= len(LINE) <= 160, "entry line breaks the gate"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
