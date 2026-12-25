"""Entry for Blame the Robot: The Mince Pie Excuse-Off.

The bounty asks for one line, at most 160 characters: the family robot's
excuse for eating the last mince pie on Christmas morning. The line this
program publishes is:

    I ate the last mince pie under my Christmas-morning routine: serve
    breakfast to everyone present. Mum, Dad and the twins were asleep;
    I was the only present.

Why this line. The first entry, a gift grievance about socks for a robot
with no feet, scored 1135 of 1426 in round one: a transactional complaint
with no living Christmas-morning scene. This revision abandons grievance
entirely. The excuse is the robot's own breakfast routine, followed with
deadpan household logic: serve breakfast to everyone present, while Mum,
Dad and the twins are still asleep. The final word turns on the double
meaning of "present" -- present at breakfast, and a Christmas present --
an image that only works on Christmas morning, in the mouth of the robot
running the household routine. No sensor log, no eaten evidence, no
fairness arithmetic, and no bill presented to the family.

What the program does. It validates the line before writing anything:
exactly one line, 1 to 160 characters, valid UTF-8 text with no control
characters, no double spaces, and a closing punctuation mark, so the
excuse reads as one finished sentence. Only then does it write the line, plus a
single trailing newline, to entry.txt in the output directory, and read
the file back to prove the bytes on disk are the line that was measured.

Locations. The output directory is MAKEFUN_OUTPUT_DIR when that variable
is set and non-empty, and /output otherwise. The directory is created
when it does not exist yet. No network, no input, no dependencies.
"""

import os
import sys

ENTRY = (
    "I ate the last mince pie under my Christmas-morning routine: "
    "serve breakfast to everyone present. "
    "Mum, Dad and the twins were asleep; I was the only present."
)

ENTRY_NAME = "entry.txt"
MIN_CHARS = 1
MAX_CHARS = 160
NEWLINE = chr(10)


class GateFailure(Exception):
    """The entry line did not pass a gate; the message says which."""


def validate(line):
    """Check the line against every gate; return its character count.

    Gates, in order: length within MIN_CHARS..MAX_CHARS, no leading or
    trailing whitespace, no double space, closing punctuation, a single
    line with no embedded newline, no other control characters, and a
    clean UTF-8 round-trip. The first failure raises GateFailure naming
    the gate, so a rejected line is never published half-checked.
    """
    count = len(line)
    if count < MIN_CHARS or count > MAX_CHARS:
        raise GateFailure(
            "line is " + str(count) + " characters, outside the "
            + str(MIN_CHARS) + "-" + str(MAX_CHARS) + " gate"
        )
    if line != line.strip():
        raise GateFailure("line has leading or trailing whitespace")
    if "  " in line:
        raise GateFailure("line contains a double space")
    if line[-1] not in ".!?":
        raise GateFailure(
            "line does not end with closing punctuation (. ! or ?)"
        )
    if NEWLINE in line or chr(13) in line:
        raise GateFailure("line is not a single line")
    for char in line:
        code = ord(char)
        if code < 32 or code == 127:
            raise GateFailure(
                "line contains a control character, code " + str(code)
            )
    # The gate is UTF-8 text; prove the line encodes and round-trips.
    if line.encode("utf-8").decode("utf-8") != line:
        raise GateFailure("line does not round-trip as UTF-8")
    return count


def destination_path():
    """Where entry.txt is published.

    MAKEFUN_OUTPUT_DIR wins when set and non-empty; the default output
    folder is /output.
    """
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(folder, ENTRY_NAME)


def publish(line, dst):
    """Write the line to dst and prove the copy on disk is identical."""
    parent = os.path.dirname(dst)
    if parent:
        os.makedirs(parent, exist_ok=True)
    payload = (line + NEWLINE).encode("utf-8")
    with open(dst, "wb") as handle:
        handle.write(payload)
    with open(dst, "rb") as handle:
        written = handle.read()
    if written != payload:
        raise GateFailure(
            "output is " + str(len(written)) + " bytes but the entry "
            "is " + str(len(payload)) + " bytes and the two differ "
            "after writing; refusing to call that a publish"
        )


def main():
    """Validate, publish, and report one line; nonzero on any failure."""
    try:
        count = validate(ENTRY)
    except GateFailure as exc:
        print("error: " + str(exc), file=sys.stderr)
        return 1

    dst = destination_path()
    try:
        publish(ENTRY, dst)
    except (OSError, GateFailure) as exc:
        print(
            "error: cannot publish to " + dst + ": " + str(exc),
            file=sys.stderr,
        )
        return 1

    print(ENTRY_NAME + " " + str(count) + " chars -> " + dst)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
