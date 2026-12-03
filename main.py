#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse — writes one original excuse to entry.txt.

Competition: u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3
Task: the funniest one-line excuse an alarm clock gives for failing to wake
its owner, at most 100 characters. The program writes exactly that line to
/output/entry.txt, the same bytes on every run.

Python standard library only, no network access, deterministic output.

SPDX-License-Identifier: MIT
"""

import os
import sys

# The entry: one line, 88 characters, a single sentence.
# The joke leans on things only a clock can say — it rang, got slapped for
# it, and answered the violence the way an employee would: a workplace
# injury claim, then back to sleep.
ENTRY = (
    "I rang at 6, you slapped me, so I filed a workplace injury "
    "claim and went back to sleep."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 100 characters,
# not only white space.
MAX_CHARS = 100


def validate_entry(text):
    """Check the entry against the competition gate before writing."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def output_dir():
    """Where entry.txt goes: /output, unless MAKEFUN_OUTPUT overrides it."""
    return os.environ.get("MAKEFUN_OUTPUT") or os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output"
    )


def main():
    entry = validate_entry(ENTRY)
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    # Round-trip guard: the file on disk must be byte-for-byte the entry —
    # no trailing newline, no encoding drift — or the run fails loudly.
    with open(path, "rb") as f:
        written = f.read()
    if written != entry.encode("utf-8"):
        raise ValueError("entry.txt on disk does not match the entry")
    print("wrote %s (%d characters)" % (path, len(entry)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
