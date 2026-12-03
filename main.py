#!/usr/bin/env python3
"""One-line router excuse writer.

Writes a single fixed excuse line to entry.txt: a home Wi-Fi router
explaining why it dropped the connection in the middle of a job
interview. Standard library only, no network access, no randomness
and no clock reads, so every run produces byte-identical output.

The line is the tournament winner from 40 candidates, judged against
the bounty brief: a router's own excuse, a twist in the last words,
every word earning its place, and a voice drawn from the router as
an eavesdropper on the interview (the candidate's answer to
"greatest weakness" was the router itself, so it left).
"""

import os
import sys

# The entry: one line, held as a single literal.
EXCUSE = (
    "I was eavesdropping on your job interview and your answer to "
    "'greatest weakness' was me, so I left."
)

MAX_CHARS = 140
EXPECTED_CHARS = 99  # the winning line, counted before writing
EXPECTED_BYTES = 99  # plain ASCII, so bytes equal characters


def build_line():
    """Return the excuse line, assembled from its two clauses.

    The first clause states what the router was doing; the second
    clause is the twist, turning the interview question back on the
    router itself, which leaves instead of answering for it.
    """
    first = "I was eavesdropping on your job interview"
    second = (
        "and your answer to 'greatest weakness' was me, so I left."
    )
    return first + " " + second


def check_line(line):
    """Check the line against the entry gate; return an error or None."""
    if not line or len(line) > MAX_CHARS:
        return "excuse must be 1 to 140 characters"
    if "\n" in line or "\r" in line:
        return "excuse must be a single line"
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        return "excuse must not contain control characters"
    if line != line.strip() or "  " in line:
        return "excuse has stray whitespace"
    if not line.endswith("."):
        return "excuse must end with a period"
    return None


def main():
    line = build_line()
    if line != EXCUSE:
        print("excuse literal does not match built line", file=sys.stderr)
        return 1
    error = check_line(line)
    if error:
        print(error, file=sys.stderr)
        return 1
    if len(line) != EXPECTED_CHARS:
        print("excuse length changed from the judged line", file=sys.stderr)
        return 1
    if len(line.encode("utf-8")) != EXPECTED_BYTES:
        print("excuse byte length changed from the judged line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
