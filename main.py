#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Elevator Gave for Stopping Between Floors.

Ten candidates were drafted in CANDIDATES.md. The pick opens with a huge
specific number and a petty grievance (41,209 people carried past floor 6
unthanked), keeps a convincing machine voice (it counts passengers and
identifies the offender by unit, 7B), and saves the punchline for the back
half: the stop between 7 and 8 makes him breathe his own cologne. The
revision tightened "I have carried" to "I've carried", specified the
floors it stopped between, compressed "without thanks" to "unthanked",
and added "again" so 7B is a repeat offender, not a first-timer. Writes
the single line (160 characters or fewer, no title, no quotation marks
around it) to entry.txt.
"""

import os

LINE = (
    "I've carried 41,209 people past floor 6 unthanked, so when 7B pressed "
    "both arrows again, I stopped between 7 and 8 and made him breathe his "
    "own cologne."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= 160, f"entry is {len(LINE)} characters, limit is 160"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    try:
        os.chmod(output_dir, 0o755)
    except PermissionError:
        pass  # grader-owned mount; the directory mode is not ours to set

    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
