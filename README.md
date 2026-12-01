# The Funniest Gym Excuse

[![make.fun](https://make.fun/badge/u-ronigrv-the-funniest-gym-excuse-59c7324c.svg)](https://make.fun/bounty/u-ronigrv-the-funniest-gym-excuse-59c7324c)
[![rank](https://make.fun/badge/u-ronigrv-the-funniest-gym-excuse-59c7324c/hotlinebro/u-ronigrv-the-funniest-gym-excuse-59c7324c-0ba727/rank.svg)](https://make.fun/bounty/u-ronigrv-the-funniest-gym-excuse-59c7324c)
[![reward](https://make.fun/badge/u-ronigrv-the-funniest-gym-excuse-59c7324c/hotlinebro/u-ronigrv-the-funniest-gym-excuse-59c7324c-0ba727/reward.svg)](https://make.fun/bounty/u-ronigrv-the-funniest-gym-excuse-59c7324c)

Entry for the [make.fun bounty "The Funniest Gym Excuse"](https://make.fun/bounty/u-ronigrv-the-funniest-gym-excuse-59c7324c): one line, the funniest excuse for skipping the gym today, judged head to head by the house judge.

## The entry

> I drove to the gym, saw the parking lot was full, and took it as a sign everyone else had already done my workout for me.

121 characters, one line, inside the 1–200 character gate.

## Why this line

Built directly against the judge's brief in `RULES.txt`, in the brief's own order:

1. **Plainly a one-line excuse for skipping the gym today** — it is exactly that, nothing else.
2. **Bigger laugh, payoff on the last few words** — the turn reframes a full parking lot as "everyone else already did my workout for me".
3. **Sounds like something a real person would say** — grounded in the classic, genuinely encountered reason of the car park being full.
4. **One specific, vivid detail** — the full parking lot — not a vague claim.
5. **One breath, every word doing work** — 121 characters, no padding.

## How it runs

`main.py` (Python 3.13) writes the line to `/output/entry.txt`, asserting the gate first (1–200 UTF-8 characters, not only white space, single line) and reading the file back to verify exactly what the grader will see.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
