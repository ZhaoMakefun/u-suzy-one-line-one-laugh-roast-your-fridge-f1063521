#!/usr/bin/env python3
"""One Line, One Laugh: Roast Your Fridge entry.

Writes one original entry (at most 200 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt).

One original one-line roast of the fridge: it hums like it pays rent, but all it produces is a judgemental 2 a.m. light and a science experiment.
"""

import os
import sys

ENTRY = 'My fridge hums like it pays rent, yet the only thing it ever produces is a light that judges me at 2 a.m. and a science experiment in the back.'

MAX_CHARS = 200


def main() -> int:
    text = ENTRY.strip()
    # Gate check: 1-200 characters, UTF-8, not only whitespace.
    if not text or len(text) > MAX_CHARS:
        print(f"entry invalid: {len(text)} chars", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry invalid: must be a single line", file=sys.stderr)
        return 1
    text.encode("utf-8")  # raises if not encodable, which it always is
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
