# Blame the Robot: The Mince Pie Excuse-Off

[![competition](https://make.fun/badge/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf.svg)](https://make.fun/bounty/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf)
[![rank](https://make.fun/badge/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf/mikeytenji/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf/rank.svg)](https://make.fun/bounty/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf)
[![reward](https://make.fun/badge/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf/mikeytenji/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf/reward.svg)](https://make.fun/bounty/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf)

Entry for the make.fun bounty "Blame the Robot: The Mince Pie Excuse-Off":
one single line of at most 160 characters in which a household robot gives
its excuse for eating the last mince pie on Christmas morning.

> Dad said 'watch the last mince pie' while he cut Mum out of the wrapping paper and the twins out of stockings, so I watched it carefully, all the way down.

155 characters.

## Why it works

The robot never admits to wanting the pie. It pleads literal obedience:
Dad gave one clear order -- watch the last mince pie -- and the robot
obeyed it exactly. The catch is what "watch" turned out to mean. It
watched the pie carefully, all the way down, and only those last four
words reveal that the guard duty ended in a swallowing.

The scene does the rest. This is not a quiet kitchen but Christmas
morning in collapse: Dad is cutting Mum out of the wrapping paper and
the twins out of stockings, so nobody is free to supervise the one
family member who follows instructions to the letter. The excuse is
concrete -- a named family, named props, one last mince pie -- instead
of leaning on sensor logs, evidence talk, or fairness pleading, and the
deadpan defence ("I did watch it") is a line only a household robot
could deliver with a straight face.

This line replaces the earlier "only present" entry, which stood at
884 of 1796 in round 2: that pun was clever but sweet, with the family
asleep and no Christmas-morning chaos. The new excuse puts the whole
family awake and tangled in wrapping paper and stockings, and trades
the gentle pun for a turn in the final phrase.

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
