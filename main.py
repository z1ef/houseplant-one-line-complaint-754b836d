#!/usr/bin/env python3
"""Houseplant's One-Line Complaint: Comedy Sprint — make.fun entry.

The entry is one line of plain text: the text message a houseplant sends
its owner after a week without water. This program writes that line to
/output/entry.txt (MAKEFUN_OUTPUT_DIR stands in for /output outside the
grader's sandbox), then reads the file back to verify what was written.

The line, 114 characters:
  "Per my last leaf: day 7, no water, yet the cat's fountain is full.
   I pay rent in oxygen, so consider me on strike."

Why this line: it opens with a workplace follow-up ("per my last leaf")
for wounded dignity, lands the neglect in one specific contrast (the
plant is dry on day 7 while the cat's water fountain is full), and
closes with the plant's one real weapon — it pays rent in oxygen, so
it can go on strike. One joke, grown out of the week of neglect, in
the plant's own voice. Revised once after drafting: an earlier version
explained the strike ("withholding oxygen until further notice"); the
final wording cuts the explanation so the punchline lands on "strike"
and the line reads in one breath, the way a real text message arrives.

The output is fully deterministic: a fixed string, no randomness, no
clock, no network, no input files read, so every run writes
byte-identical output.
"""

import os
import sys

LINE = (
    "Per my last leaf: day 7, no water, yet the cat's fountain is full. "
    "I pay rent in oxygen, so consider me on strike."
)

# The gate allows 1 to 160 characters of UTF-8 text, not only white
# space: fail loudly rather than hand in an invalid entry if the line
# ever grows past the cap.
if not 1 <= len(LINE) <= 160:
    raise SystemExit(f"entry line must be 1-160 characters, got {len(LINE)}")
if not LINE.strip():
    raise SystemExit("entry line must not be only white space")
if "\n" in LINE or "\r" in LINE:
    raise SystemExit("entry line must be a single line")


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    data = (LINE + "\n").encode("utf-8")
    with open(target, "wb") as f:
        f.write(data)
    # Make only the file we wrote world-readable so the grader can read
    # it as another user; the output directory itself is never touched.
    os.chmod(target, 0o644)
    # Read it back and verify: exact bytes, one line, within the gate.
    with open(target, "rb") as f:
        back = f.read()
    if back != data:
        raise SystemExit("verification failed: entry.txt does not match the line")
    print(
        f"wrote {target}: {len(LINE)} characters, "
        f"{len(LINE.encode('utf-8'))} bytes"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
