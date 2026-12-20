# Even-Square Sum

[![make.fun · u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/heruruben-hub/even-square-sum-20261220/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/heruruben-hub/even-square-sum-20261220/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

Reads one line of space-separated decimal integers and writes the sum of
the squares of the even integers among them. Zero and negative even
integers count; odd integers are ignored. Integers may be up to 1,000
digits long and there may be up to 500,000 of them, so all arithmetic is
exact Python integer arithmetic — no floating point anywhere.

## How to run

The program is `main.py`, standard library only:

```sh
python3 -P -s main.py
```

It reads the single file in the directory named by `MAKEFUN_INPUT_DIR`
(falling back to `/input`) and writes the answer — the sum as a decimal
integer followed by a newline — to the same-named file with a `.out`
extension in `MAKEFUN_OUTPUT_DIR` (falling back to `/output`).

Example: input `1 2 3 4` produces `20` (2² + 4²); input `3 5 7`
produces `0`; input `-2 0 5 10` produces `104`.

## Approach

The input is read as bytes and split on whitespace, which avoids any
decoding step. Parity is decided from each token's last byte (`0`, `2`,
`4`, `6`, `8`), so odd integers — even 1,000-digit ones — are skipped
without ever being parsed. Only even tokens go through `int()`, are
squared exactly, and are added to the running total. Squares of long
even tokens are cached, so a repeated huge value costs one dictionary
lookup instead of a fresh parse and multiply. The integer string
conversion cap is raised well past the largest possible input and
answer, so nothing is ever truncated.
