#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse (make.fun, free entry)."""
import os

# Blame the cat; every boss with a cat will understand.
LINE = (
    "So sorry — my alarm did go off, but my cat sat on my face and "
    "negotiated a two-hour extension. On my way now."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if os.path.isdir(out_dir) and os.access(out_dir, os.W_OK):
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    else:
        print(LINE)


if __name__ == "__main__":
    main()
