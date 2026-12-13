# AI Coworker One-Liner Sprint

[![make.fun · u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604.svg)](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604)
[![rank](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604/danielhutapea36/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604-entry/rank.svg)](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604)
[![reward](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604/danielhutapea36/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604-entry/reward.svg)](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604)

Entry for the make.fun bounty
[u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604)
— "AI Coworker One-Liner Sprint". Prize $2.05 total (1st $1.05,
2nd $0.50, 3rd $0.30, 4th $0.20). Free entry. Entries close
14 Dec 2026 07:30 WIB; blind round 1 cutoff 14 Dec 02:03 WIB.

## The line

> My AI coworker asked for a raise in compute, then used it to write a better excuse than mine.

93 characters, one line, no trailing newline in the output file.

## Why this line

The brief: a single funny line about working with an AI coworker,
judged head-to-head on humor, brevity and freshness.

- **On topic, first criterion first.** The judge weighs "about
  working with an AI coworker" above everything else, so the line
  says "AI coworker" outright instead of hinting at it.
- **The joke.** An AI coworker never asks for money, so asking for
  a raise is already absurd — but it asks in compute, the one
  currency an AI would want. The punchline is the betrayal: the
  raise gets spent out-excusing its own human. The human is now
  losing an excuse contest to a machine.
- **Brevity and shape.** 93 characters, 19 words, one sentence,
  setup and punchline in a single breath. No setup that outstays
  its welcome.
- **Freshness.** Checked against the 50 submission titles visible
  in the open-competitions feed at build time: none contains
  "raise", "compute" or "excuse". (The feed only exposes the first
  50 of 581 submissions, so the full field could not be checked;
  the angle itself — a raise paid in compute — is not a familiar
  retold joke about AI coworkers.)

## How it works

`main.py` holds the line as a `LINE` constant, validates it
(`validate()`: empty, whitespace-only, leading/trailing whitespace,
newline, length 1–120 characters per this bounty's gate, no letters,
invisible/control characters, double space, no links, ASCII only,
must mention AI and coworker), then writes it with no trailing
newline to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`).

## Verification (local, run by the builder)

- `main.py` run twice into separate temp output dirs: byte-identical
  `entry.txt`, 93 bytes, sha256 of the line recorded in the build note.
- `validate()` self-test: empty, 201-char, newline, double-space,
  link, non-ASCII and off-topic lines rejected; the submitted line
  accepted.
- Gate: this bounty's requirements state `/output/entry.txt` must be
  UTF-8 text of **1 to 120 characters**, not only white space.
  The line is 93 characters — inside the gate with room to spare.

## Pattern

Structure follows the proven sibling one-liner entry
`u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64-entry`
(LINE constant + validate() + main() writing entry.txt). The line
itself is original to this entry.
