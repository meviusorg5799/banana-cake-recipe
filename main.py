#!/usr/bin/env python3
"""Copy entry.txt beside this script to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR)."""
import os
import sys
from pathlib import Path

def main() -> int:
    here = Path(__file__).resolve().parent
    src = here / "entry.txt"
    if not src.is_file():
        print(f"error: missing {src}", file=sys.stderr)
        return 1
    try:
        text = src.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        print(f"error: cannot read {src}: {exc}", file=sys.stderr)
        return 1
    if not (1 <= len(text) <= 1000) or not text.strip():
        print(f"error: entry.txt length {len(text)} out of range 1-1000 or blank", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # Normalise to exactly one trailing newline for byte-stable output.
    payload = text.rstrip("\n") + "\n"
    (out_dir / "entry.txt").write_text(payload, encoding="utf-8", newline="\n")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
