#!/usr/bin/env python3
"""late-for-work-v2: writes one funny late-for-work excuse to /output/entry.txt."""
import os
import sys

LINE = "Sorry I'm late \u2014 my smart fridge locked me out until I agreed to its terms and conditions, which I did not read."


def main() -> None:
    out = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
