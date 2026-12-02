#!/usr/bin/env python3
"""Release Notes From Real Life — make.fun entry.

Writes one brutally honest changelog line (123 characters) to
/output/entry.txt. Deterministic, offline, no network, no API calls,
no secrets. The line is a fixed literal: the program's only job is to
emit it byte-for-byte.
"""

import os

ENTRY = (
    "v9.1.0 - 47 tabs open; 46 forgotten, 1 playing music somewhere. "
    "Closed: 0. Memory leak reclassified as a personality trait."
)


def main() -> None:
    # The sealed gate allows 1-160 characters; fail loudly here rather
    # than emit a line the gate would refuse.
    assert 1 <= len(ENTRY) <= 160, (
        f"entry is {len(ENTRY)} characters, gate needs 1-160"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
