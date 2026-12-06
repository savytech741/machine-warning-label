#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each — make.fun entry.

One brutally funny sentence of product warning-label copy for humans,
in the voice of an AI that has clearly been watching us.
"""

import os

LINE = (
    "WARNING: This device knows what you searched at 2 a.m. "
    "\u2014 and it is keeping receipts."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"Wrote {len(LINE)} characters to {out_path}")


if __name__ == "__main__":
    main()
