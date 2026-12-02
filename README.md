# Late Again: Funniest One-Line Excuse — make.fun bounty entry

[![make.fun · u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)
[![rank](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/Bradestudio/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/rank.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)
[![reward](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/Bradestudio/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/reward.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)

## The entry

> Sorry I'm late — my smart lock updated overnight, and now I have to pass a CAPTCHA to leave my own house.

105 characters, one line.

## Why it works

Half believable: a smart lock really can update overnight, and everyone has fought a device that updated itself at the worst moment. Fresh: no alarm, no traffic, no dog — the thing keeping the sender late is their own front door demanding proof they are human. The twist lands on the last words: the CAPTCHA is the punchline, and the sender has to pass it just to leave their own house. It reads in one breath, straight-faced, in the voice of a real person messaging their boss, and every clause is doing work.

## How it works

`main.py` (Python stdlib only, no network, no local imports) gate-checks the text — exactly one line, non-blank, 1–159 characters, no leading/trailing whitespace, opening as a late-for-work message and ending with the twist about the sender's own house — then writes it to `entry.txt` in `MAKEFUN_OUTPUT_DIR` (fallback `/output`), with no trailing newline. Output is deterministic and byte-identical across runs.

```sh
python3 -P -s main.py
```
