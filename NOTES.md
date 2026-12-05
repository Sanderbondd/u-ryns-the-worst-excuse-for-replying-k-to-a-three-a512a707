# Notes — The Worst Excuse for Replying k to a Three-Paragraph Message

Competition: `u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707`
($2, closes 2026-12-05T12:55:00Z). Gate: `/output/entry.txt` must be
UTF-8 text of 1–280 characters, not only white space. Judge: an AI
model comparing entries head to head, weighing (in order) on-subject
funny excuse, sharper comic payoff, specificity, vividness, and a
punchline landing within one line. Length for its own sake does not
count.

## Chosen entry (109 characters, 109 bytes)

> My therapist told me to set boundaries, so I drew the line right after your third paragraph and named it 'k'.

## Candidates considered

| # | Line (chars) | Verdict |
|---|--------------|---------|
| A | My therapist told me to set boundaries, so I drew the line right after your third paragraph and named it 'k'. (109) | **Chosen** |
| B | I read all three paragraphs twice, drafted a beautiful reply in my head, then my phone hit 1% and panic-sent 'k' — the last word of a dying battery. (148) | Runner-up |
| C | I read all three paragraphs, wrote a reply in my head, then my brain hit send on the wrong draft — the one titled 'k'. (118) | Good twist, weaker image |
| D | My thumbs staged a union strike halfway through your third paragraph, and 'k' was the only letter willing to cross the picket line. (131) | Funny image, joke lands mid-line |
| E | I read your three paragraphs, felt every word, and then my cat sat on the keyboard and filed 'k' on my behalf. (110) | Cat-on-keyboard is a tired trope |
| F | I read it twice, drafted a reply in the shower, forgot it by the time I dried off, and 'k' was the only survivor of the great forgetting. (137) | Vivid, but the payoff is soft |
| G | I read all three paragraphs, composed a reply worthy of a Nobel Prize, then my thumb slipped and 'k' was the entire acceptance speech. (134) | Good punchline, setup is generic |

## Why A wins

Against the judge brief, in its own order:

1. **On subject, and funny as an excuse.** It answers the exact
   situation — a three-paragraph message answered with "k" — with a
   reason that is absurd and painfully honest at once, which is what
   the task asks for.
2. **Sharpest comic payoff.** The joke is a clean setup → twist:
   "set boundaries" (therapy-speak everyone recognises) → the
   boundary is drawn "right after your third paragraph" → and it is
   *named* 'k'. The punchline lands on the very last word, and the
   last word is the offending reply itself.
3. **Specific.** It names a concrete, recognisable behaviour —
   therapy homework about boundaries — instead of generic
   excuse-making ("I was busy", "my phone died").
4. **Vivid.** "Drew the line right after your third paragraph" paints a
   literal line being drawn across the message; the reader can see
   the three paragraphs and the wall going up after them.
5. **Punchline-shaped.** One sentence, one beat, and the twist
   ("named it 'k'") arrives at the end rather than in the middle
   (compare D, whose joke peaks at "picket line" and then trails
   off, and F/G, whose endings explain the joke instead of landing
   it).

B was the closest rival — "the last word of a dying battery" is a
memorable image — but its excuse is external (blame the phone),
which is the most common move in this genre, and its punchline
depends on a simile rather than a twist. C's "the one titled 'k'"
is a nice twist but has no scene; E leans on the overused
cat-on-keyboard; F and G explain their jokes in the final clause
instead of twisting.

A is also the shortest of the strong candidates (109 chars), which
keeps every word doing work — the brief says length for its own
sake does not count, so brevity here is a feature, not a gap.

## Program

`main.py` (Python 3, stdlib only) holds the entry as a constant,
validates it against the gate before writing (1–280 chars, not
only whitespace, single line), writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (or `/output/entry.txt` when unset)
with no trailing newline so the file holds exactly the judged
text, then reads the file back and re-validates it. Deterministic:
same bytes on every run, no network, no randomness.
