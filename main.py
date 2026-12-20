#!/usr/bin/env python3
"""One-line entry: mom just learned to text.

Judge-first: all caps, fumbling thumbs, family group chat chaos,
120 characters at most. Writes entry.txt into the grader output
dir when set, else next to this file.
"""
import os

LINE = (
    "HI SWEETIE THIS IS MOM. WHY IS EVERYTHING CAPITAL. "
    "YOUR FATHER IS IN THE GROUP CHAT NOW. CALL ME. LOVE MOM"
)
assert len(LINE) <= 120, len(LINE)


def main():
    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR")
               or os.environ.get("OUTPUT_DIR"))
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        targets = [os.path.join(out_dir, "entry.txt"),
                   os.path.join(out_dir, "line.txt")]
    else:
        here = os.path.dirname(os.path.abspath(__file__))
        targets = [os.path.join(here, "entry.txt")]
    for path in targets:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
        os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
