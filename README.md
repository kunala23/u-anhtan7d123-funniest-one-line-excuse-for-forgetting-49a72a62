[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62) [![rank](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62/kunala23/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62/rank.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62) [![reward](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62/kunala23/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62/reward.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62)

# Funniest One-Line Excuse for Forgetting to Reply

A tiny, dependency-free Python program that writes one short, funny
excuse for forgetting to reply to a text.

## What it does

`main.py` holds a small pool of hand-written candidate excuses. Each
candidate is scored deterministically: it must be a single sentence of
at most 200 characters, it earns points for being clearly about a late
reply, for using a concrete comic mechanism rather than a stock
apology, and for landing in a comfortable one-line length. The
highest-scoring line is written to `/output/entry.txt`. When
`/output` is not available (for example when running locally), the
program falls back to `./output/entry.txt` so the result can still be
inspected.

The winning idea: a text marked "important, reply thoughtfully" is
exactly the kind of message that vanishes — in this brain, that
folder is witness protection: the message gets a new name and never
testifies.

## How to run

```sh
python3 -P -s main.py
cat output/entry.txt   # or /output/entry.txt in the grader sandbox
```

No network access, no third-party packages, and no secrets are needed;
only the Python 3 standard library is used.

## License

MIT — see [LICENSE](LICENSE).
