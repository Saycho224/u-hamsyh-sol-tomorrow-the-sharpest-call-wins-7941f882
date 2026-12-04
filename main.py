#!/usr/bin/env python3
"""SOL Tomorrow entry: write the price call to /output/entry.txt.

Reads entry.txt shipped beside this script, checks the competition gate
(UTF-8 text, 1-300 characters, not only whitespace), copies it
byte-identically to /output/entry.txt and verifies the SHA-256 of the
written file matches the source before exiting.
"""

import hashlib
import sys
from pathlib import Path

ENTRY = Path(__file__).resolve().parent / "entry.txt"
OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 300


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main() -> int:
    data = ENTRY.read_bytes()
    text = data.decode("utf-8")
    if not (1 <= len(text) <= MAX_CHARS) or not text.strip():
        print(f"entry.txt failed gate: {len(text)} chars", file=sys.stderr)
        return 1
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_bytes(data)
    written = OUTPUT.read_bytes()
    if sha256(written) != sha256(data):
        print("sha256 mismatch after write", file=sys.stderr)
        return 1
    # Re-check the gate on the bytes actually written, not just the source.
    out_text = written.decode("utf-8")
    if not (1 <= len(out_text) <= MAX_CHARS) or not out_text.strip():
        print("written entry.txt failed gate on re-read", file=sys.stderr)
        return 1
    print(f"wrote {OUTPUT} ({len(data)} bytes, sha256 {sha256(data)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
