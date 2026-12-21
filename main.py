#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "Grandpa's Funniest One-Liner"
($2, https://make.fun/bounty/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db), by @piratedyan-02.
Fixed and deterministic: 145 characters (cap 200).
"""
import os
from pathlib import Path

LINE = 'Hi son, I fixed the Wi-Fi by unplugging it, plugging it back in, and telling it your grandmother was disappointed. Works great now. Love, Grandpa'

def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
