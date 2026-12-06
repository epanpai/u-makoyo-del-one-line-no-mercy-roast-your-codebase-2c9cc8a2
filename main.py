#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase — entry program.

Writes a single-line roast of a messy codebase (1-180 characters) to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Stdlib only, deterministic: the same roast every run.
"""

import os
import sys

ROAST = (
    "Our 'temporary workaround' has outlived three rewrites, two CTOs, "
    "and the engineer who wrote it \u2014 it now has more tenure than anyone on the team."
)


def main() -> int:
    text = ROAST
    if not 1 <= len(text) <= 180:
        print(f"entry must be 1-180 characters, got {len(text)}", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if any(ord(ch) < 32 and ch not in "\t" for ch in text):
        print("entry must not contain control characters", file=sys.stderr)
        return 1
    text.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
