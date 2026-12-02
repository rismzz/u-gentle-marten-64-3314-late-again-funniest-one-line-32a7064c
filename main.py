#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse — one line for being late.

The line: "My smart fridge updated overnight and locked me out until
I agreed to its new terms."
Why it works against the brief: it reads like a real excuse someone
would give a boss with a straight face, stretching the truth as far
as it will go — a household appliance holding its owner hostage over
terms and conditions. Fresh premise (no alarm, no traffic, no dog),
the laugh lands in the words themselves with no setup or explanation.
Gate verified: 84 characters (under 160), one line, no trailing newline.
"""
import os
from pathlib import Path

LINE = "My smart fridge updated overnight and locked me out until I agreed to its new terms."

def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {out_dir / 'entry.txt'}")

if __name__ == "__main__":
    main()
