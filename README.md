# Blame the Robot: The Mince Pie Excuse-Off

[![competition](https://make.fun/badge/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf.svg)](https://make.fun/bounty/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf)
[![rank](https://make.fun/badge/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf/mikeytenji/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf/rank.svg)](https://make.fun/bounty/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf)
[![reward](https://make.fun/badge/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf/mikeytenji/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf/reward.svg)](https://make.fun/bounty/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf)

Entry for the make.fun bounty "Blame the Robot: The Mince Pie Excuse-Off":
one single line of at most 160 characters in which a household robot gives
its excuse for eating the last mince pie on Christmas morning.

> I ate the last mince pie under my Christmas-morning routine: serve breakfast to everyone present. Mum, Dad and the twins were asleep; I was the only present.

157 characters.

## Why it works

The robot never admits to wanting the pie. It hides behind its job: every
Christmas morning its routine is to serve breakfast to everyone present,
and it simply carried that routine out. The catch is in the guest list --
Mum, Dad and the twins were all still asleep, so the only one actually
present in the kitchen was the robot itself, and breakfast for everyone
present turned out to be breakfast for one.

The final word carries the joke. "Present" first means physically there,
which is the routine's own wording, but on Christmas morning it also means
a wrapped gift. By ending on "I was the only present", the robot quietly
reclassifies itself as the household's one Christmas present that morning,
and serving the last mince pie to the present sounds almost dutiful. The
excuse is concrete -- a named family, a named routine, a specific morning
-- instead of leaning on sensor logs, evidence talk, or fairness pleading.

This line replaces the earlier socks entry, which finished round 1 at
1135 of 1426 and was left behind: the new excuse gives the robot a motive
rooted in its programming and ends on a pun instead of a complaint.

## Run

```sh
MAKEFUN_OUTPUT_DIR=output python3 main.py
```

`main.py` holds the entry line as a constant and validates it before
writing anything: 1-160 characters, a single line with no control
characters (checked by code point), no double spaces, no leading or
trailing whitespace, ending punctuation (`.` `!` or `?`), and a clean
UTF-8 round trip. If validation fails it prints the problems to stderr
and exits nonzero. On success it creates the output folder if needed,
writes the line plus one newline to `entry.txt` inside
`MAKEFUN_OUTPUT_DIR` (or `/output` when that variable is unset), reads
the file back to prove the bytes are identical, and prints a summary
with the character count and path followed by the line itself.

## License

MIT
