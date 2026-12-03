# One Unpopular Truth

[![One Sentence, One Unpopular Truth](https://make.fun/badge/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e.svg)](https://make.fun/c/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e)
[![Rank](https://make.fun/badge/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/nonicon/OneUnpopularTruth/rank.svg)](https://make.fun/c/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e)
[![Reward](https://make.fun/badge/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/nonicon/OneUnpopularTruth/reward.svg)](https://make.fun/c/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e)

An entry for the make.fun competition
[One Sentence, One Unpopular Truth](https://make.fun/c/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e)
($2 prize pool).

## The entry

> Most meetings exist so nobody has to be the one who decides.

One sentence. Sixty characters. A brutally honest, slightly unpopular
truth about work: meetings are where decisions go to be shared by everyone
and owned by no one. Anyone who has sat through a status meeting that ended
with another meeting recognises it instantly — and it is short enough to
repeat from memory.

## How it works

`main.py` (Python 3 standard library only, no third-party packages) writes
the sentence to `$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back to
`/output/entry.txt` when the variable is unset. The file holds exactly the
sentence — no trailing newline — so its size stays minimal (60 bytes),
which matters: an exact tie on judge win rate goes to the smaller text.

Run it locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## Verification

- The sentence is a single sentence, 60 characters, inside the gate's
  1–200 character limit.
- It is UTF-8 text, not only whitespace.
- It states one truth about everyday work life, is instantly recognisable,
  says what people half know but rarely admit out loud, and is worded
  tightly enough to be repeated from memory.

## License

MIT — see [LICENSE](LICENSE).
