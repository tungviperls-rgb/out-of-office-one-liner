#!/usr/bin/env python3
"""Out-of-office one-liner entry.

Writes a single out-of-office auto-reply line to entry.txt.
Pure stdlib, no network, deterministic output.
"""

import os

LINE = (
    "I'm camping at Cat Tien till Tuesday - one bar of signal, "
    "dead power bank. Email me; I'll reply Wednesday, sunburned."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
