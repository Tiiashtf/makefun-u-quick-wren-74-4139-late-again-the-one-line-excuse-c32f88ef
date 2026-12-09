#!/usr/bin/env python3
"""Write the funniest believable one-line excuse for arriving late.

The program assembles candidate excuses from an everyday mishap plus a
turn of phrase, then scores each one the way a listener would: a concrete,
plausible cause, a genuine twist at the end, fresh wording instead of a
stock traffic/alarm line, and a length that lands fast. The best-scoring
line that fits the 140-character gate is written to /output/entry.txt.
"""

import os
import re

# Each candidate pairs a mishap anyone could plausibly report with the
# twist that turns it into a joke. Keeping the two halves separate lets
# the scorer reward a believable cause and a surprising ending on their
# own merits instead of trusting one pre-picked sentence.
CANDIDATES = [
    ("my bus came early, which felt illegal",
     "so I waited for the one I actually deserved"),
    ("my toddler put my shoe in the fridge",
     "so I spent ten minutes searching warm places like an optimist"),
    ("my five-year-old asked where people go when they die",
     "and breakfast became a philosophy seminar"),
    ("my elevator stopped at every floor",
     "and by the lobby I knew three neighbors' entire mornings"),
    ("I got stuck behind a garbage truck",
     "then followed it so long I know who recycles and who only performs it"),
    ("I put my keys in a safe place yesterday",
     "and that place is now classified"),
    ("my alarm did go off",
     "but I negotiated with it like a hostage and lost"),
    ("I spent ten minutes looking for my glasses while wearing them",
     "then five more deciding if that counted as a medical event"),
    ("my cat sat on my keys like she was guarding state secrets",
     "and I respect the chain of command"),
    ("the train stopped between stations",
     "long enough for strangers to start sharing snacks and life stories"),
    ("I locked my keys in the car",
     "then watched them through the window like they were enjoying the day off"),
    ("I took the stairs for my health",
     "and met every neighbor I have avoided for three years"),
]

# Concrete, everyday details make an excuse sound lived rather than
# invented; abstract filler does the opposite.
CONCRETE = {
    "bus", "toddler", "shoe", "fridge", "breakfast", "elevator", "lobby",
    "neighbors", "garbage", "truck", "recycles", "keys", "alarm",
    "glasses", "cat", "train", "stations", "snacks", "stairs", "car",
    "window", "hostage", "seminar", "optimist", "classified",
}

# Words that signal the turn: contrast, consequence, or a comparison
# that reframes the mishap.
TWIST_MARKERS = {"but", "so", "then", "like", "actually", "entire", "now"}

# Stock excuses the brief warns about; they only survive if the twist
# genuinely reinvents them, so they start with a handicap.
STOCK = {"traffic", "alarm", "bus", "train", "overslept"}


def assemble(cause: str, twist: str) -> str:
    return f"Sorry I'm late — {cause}, {twist}."


def score(line: str) -> float:
    words = re.findall(r"[a-z']+", line.lower())
    word_set = set(words)
    points = 0.0

    # Plausibility and freshness: specific everyday detail.
    points += 1.6 * len(word_set & CONCRETE)

    # The laugh: a marked turn, weighted toward the end of the line
    # where a punchline belongs.
    tail = set(words[len(words) // 2:])
    points += 2.2 * len(tail & TWIST_MARKERS)
    points += 0.8 * len(word_set & TWIST_MARKERS)

    # Stock material must earn its way back with the twist above.
    points -= 2.5 * len(word_set & STOCK)

    # Land fast: full marks in the 70-115 character band, fading
    # outside it, and a hard gate at 140 characters.
    length = len(line)
    if length > 140:
        return float("-inf")
    if 70 <= length <= 115:
        points += 4.0
    else:
        points += max(0.0, 4.0 - abs(length - 92) / 12.0)

    # One sentence only: a single terminal full stop.
    if line.count(".") != 1:
        points -= 5.0
    return points


def best_line() -> str:
    lines = [assemble(cause, twist) for cause, twist in CANDIDATES]
    ranked = sorted(lines, key=score, reverse=True)
    for line in ranked:
        print(f"{score(line):6.2f}  {len(line):3d}  {line}")
    return ranked[0]


def main() -> None:
    line = best_line()
    assert 1 <= len(line) <= 140 and line.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print("WROTE:", line)


if __name__ == "__main__":
    main()
