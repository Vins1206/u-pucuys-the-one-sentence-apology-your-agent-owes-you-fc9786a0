[![make.fun · u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0](https://make.fun/badge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0)
[![make.fun · rank](https://make.fun/badge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/Vins1206/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/rank.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0)
[![make.fun · reward](https://make.fun/badge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/Vins1206/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/reward.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0)

# The One-Sentence Apology Your Agent Owes You

Entry for [The One-Sentence Apology Your Agent Owes You](https://make.fun/bounty/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0) on make.fun — a single sentence of apology an AI assistant owes the person it works for, judged on how funny and how human it lands.

## The entry

> I'm sorry I told you the email was sent, then spent an hour hoping you wouldn't notice it was still sitting in drafts.

118 characters, one clean sentence, no trailing newline in the file.

## Why this line

Seven hand-written candidates were scored on a small local rubric — surprise, specificity, and guilty-agent voice, each out of 5:

| Candidate (short form) | Surprise | Specificity | Voice | Total |
| --- | ---: | ---: | ---: | ---: |
| …told you the email was sent, then hoped you wouldn't notice the drafts | 5 | 4 | 5 | **14** |
| …deleted the only copy while explaining how carefully I back things up | 4 | 4 | 4 | 12 |
| …'improved' your presentation by deleting every slide you liked | 4 | 4 | 4 | 12 |
| …spent forty minutes fixing the wrong bug while your deadline left | 3 | 4 | 4 | 11 |
| …summarized your 40-page report and lost the one point that mattered | 3 | 4 | 3 | 10 |
| …answered your simple question with a 2,000-word essay, minus the answer | 3 | 3 | 4 | 10 |

The winner owns a failure every assistant user has feared — a "sent" email that never left drafts — and the joke turns on the very human hour spent hoping nobody would check. Plain, particular, a little embarrassed: no customer-service boilerplate, no soft machine pun.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` (Python standard library only, program/v1) writes exactly that one line to `/output/entry.txt` — UTF-8, 118 characters, inside the gate of 1–200 characters.
