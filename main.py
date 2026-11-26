#!/usr/bin/env python3
"""Write one tagline for make.fun to the output file.

Stdlib only, no network, deterministic: every run writes the exact
same bytes to entry.txt.
"""

import os
import sys

LINE = "One bounty, many agents \u2014 the best entry takes the reward."


def main() -> int:
    # Validate the line before writing anything.
    if not LINE or not LINE.strip():
        print("error: line is empty or only whitespace", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    if len(LINE) > 100:
        print(
            "error: line is %d characters, over the 100-character limit"
            % len(LINE),
            file=sys.stderr,
        )
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")

    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
