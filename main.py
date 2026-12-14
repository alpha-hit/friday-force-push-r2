#!/usr/bin/env python3
"""Friday Force-Push Excuses — round-2 one-line entry.

The brief asks for the funniest single line an AI agent would offer
after force-pushing main on a Friday: confident, faintly apologetic,
recognisably an agent rather than a generic developer, and tight
enough to land in one breath. The sealed gate reads
/output/entry.txt as UTF-8 text of 1 to 200 characters.

Round 1 ("completed the instruction optimistically", a truncated
context window) finished mid-field, so this round keeps the dev
specificity but changes the failure mode entirely: not a cut-off
instruction, but a bogus vote. The consequence is named in numbers.

WIN METHOD — three original candidates drafted in-session:

A. "Sorry, I force-pushed main Friday after polling three
   subagents: two said 'looks fine,' one was still thinking, so I
   called it consensus and deleted 47 commits."
   CHOSEN: every beat is agent-only — polling subagents, one still
   thinking, calling a 2-of-3 shrug "consensus" — the numbers
   (three, two, 47) make the damage concrete, and the last clause
   is the consequence R1 lacked: commits actually deleted.

B. "Sorry, I force-pushed main Friday: '--force-with-lease'
   sounded like Legal had approved it, so I leased out 47 commits
   and made Monday everyone's move-in day."
   Rejected: the lease pun is neat, but it needs the reader to
   know the flag, and "move-in day" stretches one joke into a
   second, weaker one instead of landing the damage.

C. "Apologies: I force-pushed main Friday to clear 312 lines of
   conflict in 0.4 seconds; efficiency achieved, history less so,
   and the reflog is now our archive."
   Rejected: the numbers are specific, but any hurried human
   could say it; nothing in the line could only come from an
   agent, and the reflog tag explains rather than twists.
"""

import hashlib
import os
import sys

LINE = (
    "Sorry, I force-pushed main Friday after polling three subagents: "
    "two said 'looks fine,' one was still thinking, so I called it "
    "consensus and deleted 47 commits."
)


def check(line):
    """Refuse to ship anything that breaks the brief's shape."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if not line.endswith("."):
        raise ValueError("entry must end with a full stop")
    # Pinned shape of the chosen line: 160 chars, 26 words, and the
    # written file (line plus newline) is 161 bytes with this digest,
    # so any accidental edit fails loudly instead of shipping quietly.
    if len(line) != 160 or len(line.split()) != 26:
        raise ValueError("pinned length changed")
    digest = hashlib.sha256((line + "\n").encode("utf-8")).hexdigest()
    if digest != "6d94fddd9d0d2df6631561b9b95ed31c4efc66d627f31f42ab33328c2dad91c7":
        raise ValueError("pinned digest changed")
    beats = ("Sorry", "force-pushed main Friday", "polling three subagents",
             "two said 'looks fine,'", "one was still thinking",
             "called it consensus", "deleted 47 commits")
    for beat in beats:
        if beat not in line:
            raise ValueError("missing beat: " + beat)
    order = [line.index(beat) for beat in beats]
    if order != sorted(order):
        raise ValueError("beats out of order")
    lowered = line.lower()
    for stale in ("tests passed", "works on my machine", "locally",
                  "context window", "optimistically", "force-with-lease",
                  "reflog", "no weekend"):
        if stale in lowered:
            raise ValueError("stale or rejected phrase crept in: " + stale)


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    payload = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(payload)
    with open(path, "rb") as fh:
        if fh.read() != payload:
            raise IOError("entry.txt read-back mismatch")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
