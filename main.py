"""The Pillow's Alibi: One Funny Line.

Writes one excuse, spoken by a pillow defending itself for making
its owner late, to /output/entry.txt (gate: 1-160 UTF-8 characters).

Revision note: v1's winner ("In my defense, you set five alarms and
snoozed four. I'm a pillow, not a parole officer") had the right
punchline but a flat setup. v2 opens in court, quotes the owner's
own "five more minutes" back at him, and keeps the parole-officer
twist as the last beat.
"""

import os

# Draft alibis, scored below on the published brief: a pillow excuse
# first, then unexpected punchline, pillow voice, immediate clarity.
CANDIDATES = [
    "In my defense, you set five alarms and snoozed four. I'm a pillow, not a parole officer.",
    "Your honor, he snoozed five alarms and called it 'five more minutes.' I'm a pillow, not a parole officer.",
    "I didn't make you late; I held your head hostage because you drool on me and call it sleeping together.",
    "Blame the blanket. It does the tucking-in; I just take the face-first confessions.",
    "You were late because you kept saying 'five more minutes' to a bag of feathers. That's on you.",
]


def score(line: str) -> int:
    """Rough editorial score: first-person pillow voice, a concrete
    late-making detail quoted back, and one-breath length."""
    points = 0
    lowered = line.lower()
    if "i'm a pillow" in lowered or "i just" in lowered:
        points += 3
    if "snooz" in lowered and "alarm" in lowered:
        points += 2
    if "five more minutes" in lowered:
        points += 2  # the owner's own words are the evidence
    if any(word in lowered for word in ("parole", "hostage", "honor")):
        points += 2
    points -= max(0, len(line) - 110) // 10
    return points


def main() -> None:
    line = max(CANDIDATES, key=score)
    assert 1 <= len(line) <= 160, len(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
