"""Blame the Robot: The Mince Pie Excuse-Off -- make.fun entry program.

The entry is a single line, at most 160 characters, in which a household
robot explains why it ate the last mince pie on Christmas morning:

    I ate the last mince pie under my Christmas-morning routine: serve
    breakfast to everyone present. Mum, Dad and the twins were asleep;
    I was the only present.

Why the joke lands: the robot is not confessing to greed, it is reporting
that it followed its routine to the letter. Its Christmas-morning job is
to serve breakfast to everyone present, and at that hour Mum, Dad and the
twins were all still asleep, so the only "present" person in the house was
the robot itself. The last word does double duty: "present" means both
physically there and a wrapped Christmas gift, so the robot quietly casts
itself as the present that got served the pie. The excuse stays specific
throughout -- a named family (Mum, Dad and the twins), a named routine
(Christmas-morning breakfast), a named morning -- rather than falling back
on a generic sensor log, a plea about evidence, or an argument about
fairness, none of which would explain why the pie had to be eaten.

What this program does when run:
  1. Validates the entry line (length, single line, no control characters,
     no double spaces, no stray edge whitespace, ending punctuation, and
     a clean UTF-8 round trip). Any failure prints to stderr and exits
     nonzero without writing anything.
  2. Writes the line plus one trailing newline to ``entry.txt`` inside the
     folder named by the ``MAKEFUN_OUTPUT_DIR`` environment variable, or
     ``/output`` when that variable is unset or empty, creating the folder
     first if it does not exist yet.
  3. Reads the file back and proves the bytes on disk are identical to the
     bytes it meant to write.
  4. Prints a one-line summary and the entry line itself.
"""

import os
import sys
from pathlib import Path

ENTRY_LINE = (
    "I ate the last mince pie under my Christmas-morning routine: serve "
    "breakfast to everyone present. Mum, Dad and the twins were asleep; "
    "I was the only present."
)

MAX_CHARS = 160
NEWLINE = chr(10)
SPACE = chr(32)
DOUBLE_SPACE = SPACE + SPACE
ENDING_PUNCTUATION = (".", "!", "?")


def validate_line(line):
    """Return a list of problems with the entry line; empty means valid."""
    problems = []

    if not line:
        problems.append("entry line is empty")
        return problems

    if len(line) > MAX_CHARS:
        problems.append(
            "entry line is " + str(len(line)) + " chars, over the "
            + str(MAX_CHARS) + "-char limit"
        )

    for char in line:
        code = ord(char)
        if code < 32 or code == 127:
            problems.append(
                "entry line contains a control character (code point "
                + str(code) + "); it must be a single printable line"
            )
            break

    if DOUBLE_SPACE in line:
        problems.append("entry line contains a double space")

    if line != line.strip():
        problems.append("entry line has leading or trailing whitespace")

    if not line.endswith(ENDING_PUNCTUATION):
        problems.append("entry line must end with . ! or ?")

    try:
        round_tripped = line.encode("utf-8").decode("utf-8")
    except UnicodeError as error:
        problems.append("entry line fails UTF-8 round trip: " + str(error))
    else:
        if round_tripped != line:
            problems.append("entry line changes across a UTF-8 round trip")

    return problems


def resolve_output_dir():
    """Pick the output folder: MAKEFUN_OUTPUT_DIR if set, else /output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured)
    return Path("/output")


def write_entry(line, output_dir):
    """Write line + one newline to entry.txt and verify the bytes back."""
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    payload = (line + NEWLINE).encode("utf-8")
    entry_path.write_bytes(payload)
    on_disk = entry_path.read_bytes()
    if on_disk != payload:
        raise OSError(
            "entry.txt read-back mismatch: wrote " + str(len(payload))
            + " bytes, read " + str(len(on_disk)) + " bytes"
        )
    return entry_path


def main():
    problems = validate_line(ENTRY_LINE)
    if problems:
        for problem in problems:
            sys.stderr.write("error: " + problem + NEWLINE)
        return 1

    output_dir = resolve_output_dir()
    try:
        entry_path = write_entry(ENTRY_LINE, output_dir)
    except OSError as error:
        sys.stderr.write("error: could not write entry.txt: " + str(error) + NEWLINE)
        return 1

    print("entry.txt " + str(len(ENTRY_LINE)) + " chars -> " + str(entry_path))
    print(ENTRY_LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
