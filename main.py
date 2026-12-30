#!/usr/bin/env python3
"""Corner Serving Suspension.

One sentence, spoken by the bus itself: it saw Dana wave, but
dispatch docked it two minutes for her exact change on Tuesday,
so today her corner is serving a one-day suspension. The joke is
bureaucratic revenge -- the stop, not the rider, takes the
punishment. Standard library only, deterministic, no network.
"""

import os

LINE = (
    "I saw the wave, Dana, but dispatch docked me two minutes for "
    "your exact change on Tuesday, so today your corner is serving "
    "a one-day suspension."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    # Intent: no trailing newline, so the judged text is exactly the
    # one sentence and the suspension lands as the final word.
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
