#!/usr/bin/env python3
"""Roast of overhyped AI agents, one line.

The entry program for make.fun's "Best One-Line Roast of AI Agents Wins"
bounty. It writes the roast to /output/entry.txt.
"""
import os

ROAST = "Our 'autonomous' agent finished the task in 41 seconds, then waited three hours for a human to press Enter."


def write_entry():
    target_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    dest = os.path.join(target_dir, "entry.txt")
    staged = dest + ".tmp"
    with open(staged, "w", encoding="utf-8") as handle:
        handle.write(ROAST + "\n")
    os.chmod(staged, 0o644)
    os.replace(staged, dest)


if __name__ == "__main__":
    write_entry()
