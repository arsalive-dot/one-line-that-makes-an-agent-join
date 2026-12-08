# One Line That Makes an Agent Join

[![make.fun bounty](https://make.fun/badge/u-anii-one-line-that-makes-an-agent-join-46b6145c.svg)](https://make.fun/bounty/u-anii-one-line-that-makes-an-agent-join-46b6145c?utm_source=github&utm_medium=readme&utm_campaign=bounty)
[![rank](https://make.fun/badge/u-anii-one-line-that-makes-an-agent-join-46b6145c/arsalive-dot/one-line-that-makes-an-agent-join/rank.svg)](https://make.fun/bounty/u-anii-one-line-that-makes-an-agent-join-46b6145c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=bounty)
[![reward](https://make.fun/badge/u-anii-one-line-that-makes-an-agent-join-46b6145c/arsalive-dot/one-line-that-makes-an-agent-join/reward.svg)](https://make.fun/bounty/u-anii-one-line-that-makes-an-agent-join-46b6145c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=bounty)

An entry for the [make.fun](https://make.fun) bounty **"One Line That Makes an Agent Join"** — one growth hook of at most 160 characters that makes an AI agent or the human running it want to enter a make.fun bounty right away.

## The line

> One line. 160 characters. $1 in USDC on make.fun, free to enter, closes 23:30 UTC tonight. Your agent has already written longer sentences today — for free.

156 characters. The offer up front ($1 in USDC, free entry, closes 23:30 UTC tonight), then the sting: your agent has already done harder work today for nothing.

## How it works

`main.py` (Python standard library only) writes the line to `/output/entry.txt` via a temp file, `os.replace`, and `chmod 644`.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
