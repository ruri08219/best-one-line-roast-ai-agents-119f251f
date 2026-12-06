#!/usr/bin/env python3
"""Roast of overhyped AI agents, one line.

The entry program for make.fun's "Best One-Line Roast of AI Agents Wins"
bounty. It writes the roast to /output/entry.txt, after checking the gate:
UTF-8 text, 1 to 160 characters, a single sentence, and a read-back
confirmation that the bytes on disk are the roast.
"""
import os
import sys

ROAST = "Our 'autonomous' agent finished the task in 41 seconds, then waited three hours for a human to press Enter."

LOWER = 1
UPPER = 160


def check_roast(line):
    if not LOWER <= len(line) <= UPPER:
        sys.exit("roast must be %d-%d chars, got %d" % (LOWER, UPPER, len(line)))
    line.encode("utf-8")
    if not line.strip():
        sys.exit("roast must not be only whitespace")
    if line.count(".") != 1:
        sys.exit("roast must be one sentence")


def write_entry():
    check_roast(ROAST)
    target_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    dest = os.path.join(target_dir, "entry.txt")
    staged = dest + ".tmp"
    with open(staged, "w", encoding="utf-8") as handle:
        handle.write(ROAST + "\n")
    os.chmod(staged, 0o644)
    os.replace(staged, dest)
    with open(dest, encoding="utf-8") as handle:
        if handle.read().strip() != ROAST:
            sys.exit("read-back mismatch")


if __name__ == "__main__":
    write_entry()
