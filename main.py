#!/usr/bin/env python3
"""make.fun entry: Restart Required to Update: The Honest One-Line Popup.

Writes exactly one line (188 characters) to /output/entry.txt.
"""
import os

LINE = "Restart required to install updates. 40 unsaved tabs, one half-written resignation email, and 3% battery \u2014 don't worry, we'll remember everything. We won't. [Restart now] [Remind me later]"

def main():
    # Write exactly one line: strip any accidental trailing whitespace
    # and collapse any stray newline, so the output is always a single
    # 188-character line, then a newline.
    line = LINE.rstrip().replace("\n", " ")
    try:
        out_dir = "/output"
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    print(line)

if __name__ == "__main__":
    main()
