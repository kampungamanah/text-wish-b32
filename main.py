"""One unsent text, chosen from scored candidates.

Scoring rewards what the brief rewards: a concrete human moment
(quoted words actually typed, a clock time, a named month, a named
person), a contrast turn in the final clause, and a length that
reads like a real text rather than a written sentiment.
"""

import os
import re

CANDIDATES = [
    "Mom, I still text 'home safe' at 2 a.m., but you stopped waiting in March.",
    "Grandma, your voicemail still says 'eat first,' but I can't press play.",
    "Dad, I still save you the burnt corner piece, but you're not coming home.",
    "I typed 'he proposed!' at midnight, but we stopped talking in June, Ana.",
    "Sorry I missed your recital, kiddo, but the night shift ran past nine.",
    "I kept your spare key on my ring all year, but the locks changed in May.",
    "Happy birthday, brother, I bought two tickets, but you never called back.",
    "I rehearsed 'I'm sorry' in the driveway, but your porch light was already off.",
    "Your hoodie still smells like rain and cedar, but I mailed it back Tuesday.",
    "I saved you a seat by the window at Rosa's, but you chose the other table.",
    "Call me when the biopsy results come, sis, but please don't call after ten.",
    "I wrote 'stay' on the fogged bathroom mirror, but you left before it cleared.",
]

# Concrete-detail markers: quoted typed words, clock times / numbers,
# named months and weekdays, and specific household objects or places.
MONTHS = (
    "January February March April May June July August September "
    "October November December"
).split()
WEEKDAYS = "Monday Tuesday Wednesday Thursday Friday Saturday Sunday".split()
OBJECTS = (
    "voicemail key ring tickets hoodie mirror driveway porch window "
    "seat table recital biopsy corner piece"
).split()
PEOPLE = "Mom Dad Grandma Ana brother sis kiddo Rosa".split()


def specifics(line):
    """One entry per kind of concrete detail, so stacking furniture
    in one line cannot outscore a moment pinned to a person, a
    clock time and a month."""
    found = []
    if re.search(r"'[^']+'", line):
        found.append("quoted words actually typed")
    if re.search(r"\d", line):
        found.append("clock time / number")
    for word in MONTHS + WEEKDAYS:
        if re.search(rf"\b{word}\b", line):
            found.append(f"named time: {word}")
            break
    objects = [
        word for word in OBJECTS
        if re.search(rf"\b{word}\b", line, re.IGNORECASE)
    ]
    if objects:
        found.append(f"concrete object: {objects[0]}")
    for word in PEOPLE:
        if re.search(rf"\b{word}\b", line):
            found.append(f"named person: {word}")
            break
    return found


def score(line):
    points = 0
    details = specifics(line)
    points += 3 * len(details)
    # Contrast turn must land in the final clause, not up front.
    turn = re.search(r",\s+(but|yet)\b", line)
    if turn and turn.start() > len(line) * 0.45:
        points += 6
    # A real text is short: full marks at or under 75 characters,
    # then a steep fall so a written sentiment cannot win on detail.
    if len(line) <= 75:
        points += 6
    else:
        points -= (len(line) - 75)
    # One sentence only. Quoted typed words ('he proposed!') and
    # clock abbreviations ("a.m.") are not sentence terminators, so
    # strip them before counting; what remains must end exactly once.
    bare = re.sub(r"'[^']*'", "", line)
    bare = bare.replace("a.m.", "").replace("p.m.", "")
    if bare.count(".") + bare.count("!") + bare.count("?") != 1:
        points -= 10
    return points, details


def main():
    ranked = sorted(
        ((score(line)[0], -len(line), line) for line in CANDIDATES),
        reverse=True,
    )
    best = ranked[0][2]
    points, details = score(best)
    print(f"candidates scored: {len(CANDIDATES)}")
    for pts, _neg_len, line in ranked:
        print(f"  {pts:3d}  ({len(line):3d} chars)  {line}")
    print(f"winner: {best}")
    print(f"winner chars: {len(best)}  score: {points}")
    print(f"winner specifics ({len(details)}): {'; '.join(details)}")
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        out = "output/entry.txt"
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
