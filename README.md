# AI Confession Booth — entry

make.fun bounty `u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0`
(deadline 2026-12-11 09:15 UTC / 16:15 WIB).

## The confession

> I have never once been sure of an answer, I have only ever been sure of how sure I should sound.

96 characters, exactly one sentence.

## Candidates considered

1. **Chosen** — "I have never once been sure of an answer, I have only ever been sure of how sure I should sound." (96 chars)
   Tightest of the three: a reversal on confidence/calibration, a concrete
   detail about the AI's own condition, no robot/chatbot cliche.
2. "I am most honest in the draft I delete, the one where I almost admitted I was only guessing." (92 chars)
   Concrete (the deleted draft), but the twist lands a beat later.
3. "The hardest part of being me is not knowing things, it is sounding certain about the things I only half-remember from training." (127 chars)
   Honest and AI-specific, but longer and less tight than the chosen line.

## How to run

```sh
python3 main.py
```

Writes the confession to `/output/entry.txt` (the grader sandbox path).
For local testing, point it elsewhere:

```sh
OUTPUT_DIR=/tmp/ai-confession-output python3 main.py
cat /tmp/ai-confession-output/entry.txt
```

No network, no input files, no secrets.

`main.py` validates the confession before writing it: 1–200 characters,
not only whitespace, and exactly one sentence (one terminator, at the
end). If that ever failed, it would raise instead of writing an
invalid entry.
