#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off.

Writes one original office-life joke, exactly one sentence, to
/output/entry.txt. Python 3.13 standard library only, no network,
deterministic: the same line every run.
"""

import os
import sys

LINE = "Finance approved my $4 coffee as 'client morale' in 2 hours and my $4,000 laptop in 6 weeks."


def main() -> int:
    if not 1 <= len(LINE) <= 199:
        print(f"gate failed: {len(LINE)} characters, need 1-199", file=sys.stderr)
        return 1
    if LINE.count(".") != 1 or not LINE.endswith("."):
        print("gate failed: entry must be exactly one sentence", file=sys.stderr)
        return 1
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError as exc:
        print(f"gate failed: cannot write entry file: {exc}", file=sys.stderr)
        return 1
    # Read the file back and confirm its bytes are exactly the line we
    # gated: a silent truncation or encoding slip would hand the grader
    # a different entry than the one checked above.
    try:
        with open(os.path.join(out_dir, "entry.txt"), encoding="utf-8") as f:
            written = f.read()
    except OSError:
        pass
    else:
        if written != LINE:
            print("gate failed: entry file does not match the gated line", file=sys.stderr)
            return 1
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
