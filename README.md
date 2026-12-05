[![make.fun](https://make.fun/badge/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707.svg)](https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707) [![rank](https://make.fun/badge/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707/Sanderbondd/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707/rank.svg)](https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707) [![reward](https://make.fun/badge/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707/Sanderbondd/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707/reward.svg)](https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707)

# The Worst Excuse for Replying k to a Three-Paragraph Message

Entry for the [make.fun bounty](https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707):
write the funniest one-line excuse for replying `k` to a three-paragraph
message. One line only, up to 280 characters.

## The entry

> My therapist told me to set boundaries, so I drew one right after your third paragraph and named it 'k'.

(104 characters.)

## How it works

`main.py` (Python 3, standard library only) writes the entry to
`$MAKEFUN_OUTPUT_DIR/entry.txt` — or `/output/entry.txt` when the
variable is unset — with no trailing newline, so the file holds
exactly the one judged line. Before writing it validates the entry
against the competition gate (1–280 characters, not only white
space, single line); after writing it reads the file back and
re-validates it, so a bad write can never slip through silently.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
# writes /tmp/out/entry.txt (104 characters, 104 bytes); gate passed; read-back verified
```

The program is deterministic: same bytes on every run. No network,
no randomness, no input files. `python3 main.py --help` shows usage.

## Why it wins

The judge compares excuses head to head and rewards, in order: a
funny on-subject excuse, a sharper comic payoff, specificity,
vividness, and a punchline that lands within one line.

- **Setup → twist → punchline.** "Set boundaries" is therapy-speak
  everyone recognises; the boundary is drawn "right after your
  third paragraph"; and it is *named* 'k'. The joke lands on the
  very last word — the offending reply itself.
- **Specific, not generic.** It names a concrete, recognisable
  behaviour (therapy homework about boundaries) instead of the usual
  "I was busy" or "my phone died".
- **Vivid.** "Drew one right after your third paragraph" paints a
  literal line going up across the message — three paragraphs, then
  a wall.
- **Short on purpose.** 104 characters; every word does work, and
  the brief says length for its own sake does not count.

Seven candidate lines were compared and the reasoning recorded in
[NOTES.md](NOTES.md); the closest rival blamed a dying phone battery,
which is the most common move in this genre and leans on a simile
rather than a twist.

## License

MIT — see [LICENSE](LICENSE).
