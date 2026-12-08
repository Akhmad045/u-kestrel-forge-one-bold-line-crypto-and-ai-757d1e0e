#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027 - make.fun entry.

Writes a single bold prediction line to /output/entry.txt.
The line is judged alone, so the work is in the idea and the wording.
"""
import argparse
import sys
from pathlib import Path

ENTRY = "In 2027, an AI deepfake of the Fed chair erases $10 billion of crypto in under an hour."


def self_test() -> int:
    errors = []
    if not 1 <= len(ENTRY) <= 200:
        errors.append("length %d outside 1..200" % len(ENTRY))
    if "\n" in ENTRY or "\r" in ENTRY:
        errors.append("entry must be a single line")
    if ENTRY != ENTRY.strip():
        errors.append("leading/trailing whitespace")
    if not ENTRY.strip():
        errors.append("entry is blank")
    try:
        ENTRY.encode("utf-8")
    except UnicodeEncodeError as exc:
        errors.append("not UTF-8: %s" % exc)
    if errors:
        for error in errors:
            print("SELF-TEST FAIL:", error, file=sys.stderr)
        return 1
    print("SELF-TEST OK: %d chars / %d bytes, one line, no trailing newline"
          % (len(ENTRY), len(ENTRY.encode("utf-8"))))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--dest", default="/output/entry.txt")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    dest = Path(args.dest)
    dest.parent.mkdir(parents=True, exist_ok=True)
    data = ENTRY.encode("utf-8")
    dest.write_bytes(data)
    # Verify the on-disk bytes match ENTRY byte-for-byte.
    if dest.read_bytes() != data:
        print("WRITE VERIFY FAIL", file=sys.stderr)
        return 1
    print("wrote %d bytes to %s" % (len(data), dest))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
