#!/usr/bin/env python3
"""Santa's Backup Reindeer: The One-Line Naming Contest.

make.fun bounty entry: "Santa's Backup Reindeer: The One-Line Naming Contest"
(https://make.fun/bounty/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce)

Running this writes the name to /output/entry.txt and prints it:
exactly one line, 160 characters or fewer.
"""

import os

ENTRY = (
    "Spareancer, Santa's backup reindeer: on standby since 1998, knows "
    "every route by heart, and is still waiting for Rudolph to call in sick."
)

if __name__ == "__main__":
    if not 1 <= len(ENTRY) <= 160:
        raise SystemExit("entry must be 1-160 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
