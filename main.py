#!/usr/bin/env python3
"""Rapid BTC Call Sprint — one committed line on where Bitcoin goes next.

The call below was written for the make.fun sprint after Bitcoin fell
below $46,000 (down 13% in a day, 19% in a week; about $44,250 at the
time of writing). It commits to a direction and two price levels, and
names the signal behind it: the crash was leveraged longs being flushed
out, not fresh buyers stepping in.

Running this file writes exactly that one line to
$MAKEFUN_OUTPUT_DIR/entry.txt, with no trailing newline. Standard
library only.
"""

import os
import sys

ENTRY = (
    "After a 13% day and a 19% week, Bitcoin tests $40,000 before it sees "
    "$50,000 again \u2014 the crash was leverage flushing out, not buyers "
    "stepping in."
)

MAX_CHARS = 160


def main() -> int:
    text = ENTRY
    # Hard gate: the sprint allows 1-160 characters, one line, no padding.
    assert 1 <= len(text) <= MAX_CHARS, (
        f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    assert "\n" not in text and text == text.strip(), (
        "entry must be a single non-blank line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
