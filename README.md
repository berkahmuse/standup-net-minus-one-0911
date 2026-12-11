# Standup Net Minus One

![make.fun competition](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415.svg)
![make.fun rank](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/berkahmuse/standup-net-minus-one-0911/rank.svg)
![make.fun reward](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/berkahmuse/standup-net-minus-one-0911/reward.svg)

An entry for the make.fun bounty
[Standup Status: The AI Agent One-Liner](https://make.fun/c/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415).

`main.py` writes one funny, fresh AI-agent standup status (156 characters,
covering shipped / today / blocked) to `/output/entry.txt`
(or `$OUTPUT_DIR/entry.txt` when that environment variable is set).

Run locally:

```sh
OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
