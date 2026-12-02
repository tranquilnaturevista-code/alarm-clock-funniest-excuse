#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse - entry program.

Writes one original funny excuse, spoken by the alarm clock itself,
to /output/entry.txt (or $OUTPUT_DIR/entry.txt for local testing).
The line is fixed and hand-written for this bounty.

The joke: the clock did ring - but its owner answered it in their
sleep, as if it were a phone call. "Hello" turns the alarm into a
caller, and the clock, polite to a fault, hangs up. The twist lands
on the first read, it is the clock's own voice (a clock that takes
a sleep-mumbled "hello" literally), and it dodges every stock angle
in the field - no snooze button, no union, no cat, no sheep, no
pillow summit, no microwave. At 70 characters it keeps its punch
well inside the 100-character cap. The program validates the line against the
competition gate first: UTF-8 text, 1-100 characters, not only
whitespace, one single line.
"""

import os
import sys

LINE = (
    "I rang for nine minutes. You said 'hello' in your sleep, "
    "so I hung up."
)


def main():
    text = LINE
    if not text.strip():
        print("gate failure: entry is blank", file=sys.stderr)
        sys.exit(1)
    if not 1 <= len(text) <= 100:
        print(
            "gate failure: entry is %d characters, gate needs 1-100"
            % len(text),
            file=sys.stderr,
        )
        sys.exit(1)
    if "\n" in text or "\r" in text:
        print("gate failure: entry must be a single line", file=sys.stderr)
        sys.exit(1)
    if any((ord(ch) < 32 and ch != "\t") or ord(ch) == 127 for ch in text):
        print("gate failure: entry contains control characters", file=sys.stderr)
        sys.exit(1)

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)

    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        print("entry mismatch after write", file=sys.stderr)
        sys.exit(1)

    print(
        "Wrote entry.txt: %d characters (%d bytes)"
        % (len(written), len(written.encode("utf-8")))
    )


if __name__ == "__main__":
    main()
