#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping.

Deterministic composer: a small pool of candidate one-line excuses, each
in the router's own voice, is scored against the judge's brief in the
brief's order (on-subject router excuse, funniest on first read with a
sharp twist, concrete router-specific detail, quotable out loud,
original rather than a stock excuse), and the best-scoring line is
written to /output/entry.txt.

No randomness, no network, no clock: the same input always produces the
same output byte for byte.
"""

import os
import sys

# Candidate excuses. Each is scored below; the winner is picked by score,
# ties broken by list order. The crowded angles in a field of 800+ are
# excluded or scored down: the neighbour's microwave, too many devices,
# "I didn't drop you", leaving the group chat, fainting, triage, one bar,
# DHCP leases. The winner turns on the one ritual every router owner
# performs on the router and never tolerates back: the ten-second unplug.
CANDIDATES = [
    # 1. WINNER. The double standard of the reset ritual: you unplug the
    # router for ten seconds and call it a fix; it drops you for ten
    # seconds and it is suddenly the problem. Concrete router detail
    # (being unplugged), sharp twist in the second clause, lands spoken
    # in one breath, and nobody else in the field is working this angle.
    "You unplug me for ten seconds and call it a fix; I drop you for "
    "ten seconds and suddenly I'm the problem.",
    # 2. Search-history judgement. Funny and quotable, but the router
    # detail is thin (blinking as judging is a stretch) and the
    # search-history gag is a familiar one.
    "I saw your search history at 3 a.m. and needed a moment alone to "
    "process it \u2014 the blinking was me judging you, silently.",
    # 3. Router on strike. The fridge getting a better spot is a nice
    # concrete grievance, but "too many devices" is the crowded angle
    # the brief itself names, and the twist arrives late.
    "I'm not down, I'm on strike: 38 devices, zero thanks, and the "
    "fridge gets a better spot in this house than me.",
    # 4. The undignified network name. Original and router-specific, but
    # it needs the reader to know the pun-name tradition, so it lands
    # softer on first read than the winner.
    "You named me 'Pretty Fly for a Wi-Fi' and expected dignity? I drop "
    "you now and then to remind you who's really in charge here.",
    # 5. Boss-call timing. A real snap at the end, but the excuse is
    # about the human's meeting, not the router's life, and "feel seen"
    # is a stock phrase.
    "I only drop during your boss's call because that's the one time "
    "all 200 megabits of me feel truly seen.",
    # 6. The neighbour's microwave, kept only as the foil it is: the
    # single most crowded angle in the field, scored down hard on
    # originality however well it is phrased.
    "Sorry, the neighbour's microwave started telling war stories again "
    "and I had to pretend to be dead until it stopped.",
]

# Rubric weights, in the judge brief's order.
WEIGHTS = {
    "subject": 3.0,    # router's excuse for dropping, in its own voice
    "twist": 2.5,      # funniest on first read, sharp twist
    "detail": 2.0,     # concrete router-specific detail
    "quotable": 1.5,   # lands said out loud as one spoken line
    "original": 1.0,   # original, not a familiar/stock excuse
}

# Per-candidate sub-scores (0..1) against the five criteria, with the
# reasoning recorded in the comments above each candidate. Totals:
#   1: 3*1  + 2.5*1  + 2*1  + 1.5*1  + 1*1  = 10.00 <- winner
#   2: 3*.9 + 2.5*.9 + 2*.5 + 1.5*.9 + 1*.6 =  8.90
#   3: 3*1  + 2.5*.7 + 2*.8 + 1.5*.8 + 1*.5 =  8.05
#   4: 3*.9 + 2.5*.7 + 2*.8 + 1.5*.7 + 1*.9 =  8.00
#   5: 3*.8 + 2.5*.8 + 2*.4 + 1.5*.8 + 1*.6 =  7.40
#   6: 3*1  + 2.5*.6 + 2*1  + 1.5*.7 + 1*.1 =  7.65
SCORES = [
    {"subject": 1.0, "twist": 1.0, "detail": 1.0, "quotable": 1.0,
     "original": 1.0},
    {"subject": 0.9, "twist": 0.9, "detail": 0.5, "quotable": 0.9,
     "original": 0.6},
    {"subject": 1.0, "twist": 0.7, "detail": 0.8, "quotable": 0.8,
     "original": 0.5},
    {"subject": 0.9, "twist": 0.7, "detail": 0.8, "quotable": 0.7,
     "original": 0.9},
    {"subject": 0.8, "twist": 0.8, "detail": 0.4, "quotable": 0.8,
     "original": 0.6},
    {"subject": 1.0, "twist": 0.6, "detail": 1.0, "quotable": 0.7,
     "original": 0.1},
]


def score(index: int) -> float:
    """Total score of candidate `index` against the rubric, 0..10."""
    return sum(WEIGHTS[k] * v for k, v in SCORES[index].items())


def pick() -> str:
    """Pick the best-scoring candidate; ties break by list order."""
    best_line, best_score = None, -1.0
    for i, line in enumerate(CANDIDATES):
        s = score(i)
        if s > best_score:
            best_line, best_score = line, s
    return best_line


def main() -> int:
    line = pick()
    # Gate check, mirroring the competition gate: UTF-8 text, 1-200 chars,
    # not whitespace-only, exactly one line.
    if not (1 <= len(line) <= 200):
        raise SystemExit("entry fails length gate: %d chars" % len(line))
    if not line.strip():
        raise SystemExit("entry is whitespace-only")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry is not one line")
    line.encode("utf-8")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Single line, no trailing newline, UTF-8.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
