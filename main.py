#!/usr/bin/env python3
"""Round 6 entry for "What Your Phone Battery Really Thinks of You Wins".

Brief: one line, 25 words or fewer, in the voice of a phone battery
down to its last 3%, summing up the choices that led there. Funniest
first, sharp everyday relatability second, punchy economy third;
one specific detail from an ordinary week should do the work.

History shaping this round: round 4's bookshelf line (rank 324 of
4445) proved the winning shape -- a specific ordinary failure, the
battery as the injured party who paid for it, and a short verdict
landing last. Round 5's clever-lie line fell to 818 of 4637, so the
witness-to-a-lie shape is dropped and the injured-party shape is
kept with completely fresh detail. Sunset, directions, unsent
drafts, bookshelf, charger, fridge, shower and five-minutes-away
are all spent and avoided.

Three original candidates drafted in-session:

1. "I'm at 3% because you set six alarms for the gym, snoozed
   all six, then logged the workout you dreamed."
   CHOSEN. The battery paid twice for a morning that never
   happened: it rang six times for a gym trip that stayed in bed,
   then did the bookkeeping for exercise that existed only in a
   dream. Six alarms and snoozing every one is instantly
   recognisable, "logged" makes the battery the unwilling clerk
   of the fraud, and the verdict "the workout you dreamed" lands
   last in four words. Twenty words, no explaining.

2. "I'm at 3% because you kept me awake translating your
   landlord's 'per my last email' into threats you never sent."
   REJECTED. The landlord phrase is specific and "never sent" is
   a clean verdict, but translating-into-threats needs a beat of
   thought to parse, and a battery kept awake is a complaint
   shape the field has worn smooth.

3. "I'm at 3% because you zoomed into your own holiday photos
   hunting for strangers, and found only your thumb, in every
   single one."
   REJECTED. The thumb is a strong visual punchline, but the
   battery is a bystander showing photos rather than the injured
   party who paid, and at 23 words it spends its economy getting
   to the joke instead of landing it.

The program is deterministic, standard library only. It prints the
chosen line and writes it, with a trailing newline, to entry.txt
in MAKEFUN_OUTPUT_DIR when set, otherwise the current directory.
"""

import hashlib
import os
import sys

# The line in its three beats: the charge the battery states, the
# failure it paid for, and the verdict it delivers last.
CHARGE = "I'm at 3% because you"
FAILURE = "set six alarms for the gym, snoozed all six,"
VERDICT = "then logged the workout you dreamed."

WORD_LIMIT = 25
EXPECTED_WORDS = 20

# Angles spent in earlier rounds; none may reappear.
SPENT = (
    "sunset", "directions", "draft", "bookshelf", "charger",
    "fridge", "shower", "five minutes away", "landlord", "thumb",
)


def compose():
    """Assemble the single entry line from its beats, in order."""
    return " ".join((CHARGE, FAILURE, VERDICT))


def validate(line):
    """Raise ValueError unless the line obeys the brief exactly."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if line != line.strip():
        raise ValueError("entry carries surrounding whitespace")
    words = line.split()
    if not 1 <= len(words) <= WORD_LIMIT:
        raise ValueError(
            f"entry is {len(words)} words; brief allows {WORD_LIMIT}"
        )
    if len(words) != EXPECTED_WORDS:
        raise ValueError(
            f"entry shape drifted: {len(words)} words, "
            f"expected {EXPECTED_WORDS}"
        )
    if not line.startswith("I'm at 3% because you "):
        raise ValueError("entry must open in the battery's voice at 3%")
    if line.count("3%") != 1:
        raise ValueError("the charge is stated exactly once")
    if not line.endswith("the workout you dreamed."):
        raise ValueError("the verdict must land last")
    lowered = line.lower()
    for angle in SPENT:
        if angle in lowered:
            raise ValueError(f"entry reuses a spent angle: {angle}")
    # Joke order is load-bearing: alarms set, alarms snoozed, then
    # the dreamed workout logged. Any other order spoils it.
    beats = ("set six alarms", "snoozed all six,",
             "logged the workout you dreamed.")
    positions = [line.index(beat) for beat in beats]
    if positions != sorted(positions):
        raise ValueError("entry beats are out of order")
    # The number six is stated twice on purpose: six alarms set,
    # all six snoozed. Losing either half loses the injury.
    if line.count("six") != 2:
        raise ValueError("six alarms must be set and all six snoozed")
    # One ordinary detail carries the line; stacking a second
    # grievance (a recipe, a landlord, a map) would dilute it.
    for extra in ("recipe", "map", "email", "photo", "video"):
        if extra in lowered:
            raise ValueError(f"entry stacks a second grievance: {extra}")
    return len(words)


def emit(line):
    """Write the line to entry.txt and return the path written."""
    payload = line + "\n"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(payload)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != payload.encode("utf-8"):
        raise ValueError("read-back does not match the entry")
    if len(hashlib.sha256(written).hexdigest()) != 64:
        raise ValueError("entry digest is malformed")
    return path


def main():
    line = compose()
    word_count = validate(line)
    emit(line)
    sys.stdout.write(line + "\n")
    print(f"({word_count} words)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
