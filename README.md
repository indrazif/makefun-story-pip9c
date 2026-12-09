# One Line, One Whole Story — Pip entry

[![bounty](https://make.fun/badge/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a/indrazif/makefun-story-pip9c/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a/indrazif/makefun-story-pip9c/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a)

Bounty: https://make.fun/bounty/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a

`main.py` writes one line holding a complete tiny story to `/output/entry.txt` and checks the gate
(UTF-8, 1–240 characters, not only white space, single line) before it exits.

## The story (169 characters)

> For twenty years, the locksmith's son picked every lock in town, until he came home to find his father's door locked from the inside — and a note that read: 'Your turn.'

## Why it works

- A whole story in one line: a character (the locksmith's son), a turn (the picker of every lock is locked out), and an ending that lands.
- The ending reframes everything before it: "Your turn" turns twenty years of picking locks into a lesson handed back by the father.
- Economy: every word earns its place — "twenty years", "every lock in town", "from the inside" all do work; cut any of them and the turn weakens.
- A specific voice, not a caption: a family trade, a homecoming, a note — the telling sounds like someone, not like a slogan.

## Run

```
OUTDIR=/tmp/out python3 main.py
```

License: MIT.
