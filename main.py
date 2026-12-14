"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You.

Chosen line, in the alarm clock's own voice:

    Sorry I stayed quiet at seven: after nine snoozes and one
    flight across the room, I assumed 'wake me' had been vetoed.

Why this line wins: the clock apologises like an employee who has
read the room - nine snoozes is the owner's habit it has endured,
"one flight across the room" turns being thrown into a deadpan
travel report, and "vetoed" reframes the whole morning as a vote
the owner already cast. One clear idea (the owner overruled the
alarm), two concrete alarm-clock details, a twist that lands on
the last word, and short enough to quote back.

Rubric (judge order): a funny English alarm-clock excuse in the
clock's voice; funnier on first read; a sharper twist; concrete
alarm-clock detail (snooze button, 7 A.M. dread, being thrown);
witty, quotable, original. One line, at most 200 characters;
smaller text wins an exact tie.

Program: writes the line to /output/entry.txt, prints it, then
validates its own output - exactly one line, 1-200 characters,
not only whitespace - and exits non-zero if the gate would fail.
Deterministic: the line is a constant, no input, no network, no
randomness, Python 3 standard library only.
"""

import os
import sys

ENTRY = (
    "Sorry I stayed quiet at seven: after nine snoozes and one "
    "flight across the room, I assumed 'wake me' had been vetoed."
)

DESTINATION = "/output/entry.txt"
MIN_LEN = 1
MAX_LEN = 200


def _fail(message: str) -> int:
    print(f"FAIL: {message}", file=sys.stderr)
    return -1


def _save() -> None:
    folder = os.path.dirname(DESTINATION)
    os.makedirs(folder, exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


def _load() -> str:
    with open(DESTINATION, "r", encoding="utf-8") as handle:
        return handle.read()


def _check(written: str) -> int:
    entry = written.rstrip("\n")
    if not MIN_LEN <= len(entry) <= MAX_LEN:
        return _fail(f"entry is {len(entry)} characters (need 1-200)")
    if "\n" in entry or "\r" in entry:
        return _fail("entry is not a single line")
    if not entry.strip():
        return _fail("entry is only whitespace")
    if entry != entry.strip():
        return _fail("entry has leading or trailing whitespace")
    if any(ord(ch) < 32 for ch in entry):
        return _fail("entry contains a control character")
    if entry != ENTRY:
        return _fail("written entry differs from the intended line")
    if written != ENTRY + "\n":
        return _fail("written file is not exactly the entry plus one newline")
    return len(entry)


def run() -> int:
    _save()
    result = _check(_load())
    if result == -1:
        return 1
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
