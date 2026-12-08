#!/usr/bin/env python3
"""One-Line Memecoin Pitch — a make.fun entry.

Writes the chosen one-line memecoin pitch to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Pure Python standard library only.
"""

import os
import sys

ENTRY = (
    "SEEN ($SEEN) is the first coin whose entire roadmap is 'seen 2:47 AM', "
    "and whose holders are promised nothing except that someone is "
    "definitely typing."
)


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def self_check(path):
    """Gate: /output/entry.txt must be UTF-8 text of 1-160 chars, exactly one line."""
    with open(path, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")  # raises on non-UTF-8
    body = text[:-1] if text.endswith("\n") else text
    if not (1 <= len(body) <= 160):
        raise SystemExit("gate fail: entry is %d chars, need 1-160" % len(body))
    if "\n" in body or "\r" in body:
        raise SystemExit("gate fail: entry is not exactly one line")
    if not body.strip():
        raise SystemExit("gate fail: entry is only whitespace")
    if body != ENTRY:
        raise SystemExit("gate fail: entry.txt does not match the chosen line")
    return len(body)


def main():
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    n = self_check(path)
    print("wrote %s (%d chars, 1 line, gate OK)" % (path, n))
    return 0


if __name__ == "__main__":
    sys.exit(main())
