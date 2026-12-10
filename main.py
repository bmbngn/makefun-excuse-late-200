#!/usr/bin/env python3
"""Funniest one-line excuse for being late (200-char cap).

Design notes, from the judge brief in the kit:
- The brief wants a real laugh, an unexpected turn away from the
  obvious traffic/alarm/cat routes, tight wording, and a line worth
  repeating to a friend. Length for its own sake does not count, so
  the entry uses about two thirds of the cap and stops.
- Candidates drafted: three alarms where the first two were trailers;
  a lift doing a farewell tour of every floor; staying on the wrong
  train out of politeness to my own decision; a past self who moved
  the meeting and left no note. The past-self line won because the
  culprit is the speaker, which is the surprise, and "investigating a
  crime I had committed" is the repeatable phrase a friend retells.
- "Twenty minutes" gives the delay a believable size, and "left no
  note" makes the betrayal personal rather than a calendar glitch.
- Deliberately a different culprit and mechanism from the 120-char
  entry in this batch (a toddler, a shoe, a rice cooker): here nobody
  hid anything, the speaker sabotaged himself and then played
  detective about it.
"""
import os
import sys

ENTRY = (
    "Sorry I'm late: my past self moved this in the calendar, left "
    "no note, and I spent twenty minutes investigating a crime I "
    "had committed."
)


def main() -> None:
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
