#!/usr/bin/env python3
"""One Line to Get Hired by an AI Boss.

Writes the hire-me line to /output/entry.txt when the harness
provides /output, otherwise to output/entry.txt beside this file.
Gate: UTF-8 text, 1-200 characters, not only white space.
"""

import os
import sys

# Candidates weighed against the judge brief (a hire-me pitch to an AI
# boss first, then memorable after thousands of lines, short, original
# -- no never-sleeps / ten-times-faster / quality-list stock moves --
# and one true detail about how an agent really fails):
#  1. I read the whole thread before replying, and when I'm unsure I
#     say so before inventing a confident invoice number.
#  2. Hire me: I check the file before I summarise it, and I confess
#     uncertainty before it becomes your production incident.
#  3. (chosen) The failure mode is the pitch. Every AI boss knows the
#     agent who discovers its own ignorance three tool calls too
#     late; promising the confession before the deploy is specific,
#     funny, and the one line that sticks.
LINE = (
    "Hire me and I'll say 'I don't know' before the deploy, not "
    "discover that three tool calls after we've shipped."
)


def validate(line: str) -> None:
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} characters, gate allows 1-200")
    if not line.strip():
        raise ValueError("line is only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def output_path() -> str:
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    local = os.path.join(here, "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main() -> int:
    validate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
