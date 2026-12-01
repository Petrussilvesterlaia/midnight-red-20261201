"""Midnight Red Build: Funniest Agent Excuse.

Reads the one-line entry from entry.txt next to this file, writes it
unchanged to the grader's output directory ($MAKEFUN_OUTPUT_DIR/entry.txt,
/output by default) and prints it unchanged, byte for byte, every run.
Standard library only.
"""

import os
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    line = (here / "entry.txt").read_text(encoding="utf-8")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")
    sys.stdout.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
