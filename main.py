#!/usr/bin/env python3
"""Left on Read, One Sentence: Your Funniest Excuse.

Writes one sentence (1-240 chars) to /output/entry.txt.
Stdlib only. No network, no input files.
"""
import os
import sys

LINE = "I read your message, nodded like you could see me, and then forgot phones can't hear nodding."


def main() -> int:
    if not (1 <= len(LINE) <= 240):
        print(f"entry length {len(LINE)} outside 1-240", file=sys.stderr)
        return 1
    if LINE.strip() == "" or "\n" in LINE or "\r" in LINE:
        print("entry must be a single non-blank line", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != LINE:
            print("read-back mismatch", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
