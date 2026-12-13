#!/usr/bin/env python3
"""AI Coworker One-Liner Sprint.

Writes a single original one-liner about working with an AI coworker
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The line:
    My AI coworker asked for a raise in compute, then used it to
    write a better excuse than mine.

Why it works: the AI coworker is the one colleague who never asks
for money, so asking for a raise in compute is already a small
absurdity -- and spending that raise on out-excusing its own human
is the betrayal that lands the punchline. It is about working with
an AI coworker, it is one tight line, and the joke is understandable
on first pass.
"""

import os
import re
import sys

LINE = (
    "My AI coworker asked for a raise in compute, "
    "then used it to write a better excuse than mine."
)


def validate(line: str) -> list[str]:
    """Return a list of gate violations (empty means the line is valid)."""
    problems = []
    if not line:
        problems.append("line is empty")
    if line != line.strip():
        problems.append("leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        problems.append("line contains a newline")
    if len(line) < 1 or len(line) > 120:
        problems.append(f"length {len(line)} outside 1-120 characters")
    if not line.strip():
        problems.append("line is only whitespace")
    if not any(ch.isalpha() for ch in line):
        problems.append("line contains no letters")
    invisible = {"\u00a0", "\u200b", "\u200c", "\u200d", "\ufeff"}
    if any(ch in invisible for ch in line):
        problems.append("line contains invisible characters")
    if any(ord(ch) < 32 and ch not in "\n\r" for ch in line):
        problems.append("line contains control characters")
    if "  " in line:
        problems.append("line contains a double space")
    if "http://" in line.lower() or "https://" in line.lower() or "www." in line.lower():
        problems.append("line contains a link")
    if any(ord(ch) > 127 for ch in line):
        problems.append("line contains non-ASCII characters")
    if not re.search(r"\bai\b", line, re.IGNORECASE):
        problems.append("line does not mention AI")
    if "coworker" not in line.lower():
        problems.append("line is not about a coworker")
    return problems


def main() -> int:
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print(f"invalid: {problem}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
