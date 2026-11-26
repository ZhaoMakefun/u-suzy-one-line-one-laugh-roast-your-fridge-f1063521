#!/usr/bin/env python3
# One Line, One Laugh: Roast Your Fridge.
# The roast in one breath: the fridge hums as if it pays rent, yet
# its only output is a light that judges you at 2 a.m. and a
# science experiment quietly growing at the back. All talk, no cooking.

from pathlib import Path
import os
import sys

ROAST = 'My fridge hums like it pays rent, yet the only thing it ever produces is a light that judges me at 2 a.m. and a science experiment in the back.'
CAP = 200


def check(text):
    """Return an error string, or None when the line passes every rule."""
    if text == "":
        return "empty entry"
    if len(text) > CAP:
        return f"entry is {len(text)} chars, over the {CAP} cap"
    for bad in ("\n", "\r"):
        if bad in text:
            return "entry spans more than one line"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return "entry is not UTF-8 encodable"
    return None


def save_roast():
    entry = ROAST.strip()
    flaw = check(entry)
    if flaw is not None:
        print(f"cannot save entry: {flaw}", file=sys.stderr)
        raise SystemExit(1)
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(entry, encoding="utf-8")


save_roast()
