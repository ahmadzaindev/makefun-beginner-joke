"""Five Alarms, All Snoozing in Shifts.

Brief order: (1) one short funny one-liner, (2) twist on first
read, (3) punchline clear read aloud, (4) no wasted words,
(5) fresh and relatable, nothing mean or dark.
Gate: 1-200 characters in entry.txt.
"""

import os

LIMIT = 200

CANDIDATES = [
    "I hired five alarms to make me a morning person; they "
    "formed a union and now snooze in shifts.",
    "I bought a book on procrastination in January, and the "
    "bookmark is still holding page one hostage.",
    "My wallet and I are in a long-distance relationship: "
    "every time we meet, it leaves lighter.",
    "I checked the fridge three times hoping dinner had "
    "filed a change-of-address form.",
    "My houseplant droops whenever I forget to water it, "
    "which is its way of filing a complaint.",
]

# Everyday scenes a beginner recognises instantly (criterion 5).
SCENES = ("alarm", "bookmark", "wallet", "fridge", "houseplant",
          "morning", "january", "hired")
# Twist machinery: the last clause reframes the first.
TWISTS = ("in shifts", "hostage", "leaves lighter",
          "change-of-address", "complaint", "union")
STOCK = ("emotional baggage", "why did the", "knock knock",
         "dad joke", "lol")


def score(line):
    low = line.lower()
    total = 0
    total += 8 * sum(s in low for s in SCENES)
    # Punchline saved for the end: twist in the final words.
    tail = " ".join(low.rstrip(".!?").split()[-4:])
    total += 12 if any(t in tail for t in TWISTS) else 0
    total += 5 if ";" in line or "," in line else 0
    # Economy: a one-liner that lands in one breath.
    total -= abs(len(line) - 80) // 12
    total -= 20 * sum(s in low for s in STOCK)
    if len(line) + 1 > LIMIT:
        total -= 200
    return total


def pick():
    return sorted(CANDIDATES, key=lambda c: (-score(c), c))[0]


def main():
    line = pick()
    assert 1 <= len(line) + 1 <= LIMIT
    assert "\n" not in line
    payload = line + "\n"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w",
                  encoding="utf-8") as fh:
            fh.write(payload)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(payload)
    print(line)
    print(f"[{len(payload)} chars]")


if __name__ == "__main__":
    main()
