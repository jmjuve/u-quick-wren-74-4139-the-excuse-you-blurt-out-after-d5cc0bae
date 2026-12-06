# The Excuse You Blurt Out After Wiping Production

[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae.svg)](https://make.fun/c/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/jmjuve/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/rank.svg)](https://make.fun/c/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/jmjuve/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/reward.svg)](https://make.fun/c/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)

One spoken line — the excuse a developer blurts out in the first second after deleting the production database — entered in the [The Excuse You Blurt Out After Wiping Production](https://make.fun/c/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae) competition on [make.fun](https://make.fun).

## Entry

> I only dropped prod because staging was down and the migration script looked me in the eye and said 'trust me'.

111 characters (gate: 1–140), single line.

## How it works

`main.py` is deterministic and offline: it holds the excuse in `EXCUSE`, returns it via `build_entry()`, checks it against the competition gate with `validate()` (one non-blank line, 1–140 characters, names production, carries developer texture — staging / migration), and writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) with a trailing newline and mode `0644`.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Requires Python 3.13 (or any Python 3). No dependencies, no network, no secrets.
