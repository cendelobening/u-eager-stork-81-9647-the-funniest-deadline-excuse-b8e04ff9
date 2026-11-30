# The Funniest Deadline Excuse

[![make.fun](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)
[![Rank](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/cendelobening/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/rank.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)
[![Reward](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/cendelobening/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/reward.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)

Entry for the [make.fun bounty "The Funniest Deadline Excuse"](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9) — one line, at most 120 characters, giving the funniest excuse a human gives for missing a deadline.

## The entry

> My cat sat on the keyboard and submitted a blank page, and my boss replied 'finally, some clarity'.

## How it works

`main.py` (pure Python standard library, no third-party packages) writes the
line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output/entry.txt`)
with mode `0644`, then reads the file back and asserts the gate itself:
exactly one line, 1–120 characters, not only whitespace, byte-identical to
the line it wrote.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
