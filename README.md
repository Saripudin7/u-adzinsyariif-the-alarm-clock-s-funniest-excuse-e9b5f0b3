[![make.fun](https://make.fun/badge/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3.svg)](https://make.fun/c/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)
[![Rank](https://make.fun/badge/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/Saripudin7/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/rank.svg)](https://make.fun/c/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)
[![Reward](https://make.fun/badge/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/Saripudin7/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/reward.svg)](https://make.fun/c/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)

# The Alarm Clock's Funniest Excuse

One original one-line excuse (88 characters, a single sentence) for the
make.fun bounty
[u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3](https://make.fun/c/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3):
an alarm clock explains why it let its owner sleep in — it rang, got
slapped for it, and answered like an employee: a workplace injury claim,
then back to sleep.

> I rang at 6, you slapped me, so I filed a workplace injury claim and went back to sleep.

## How to run

```sh
python3 main.py
```

Writes the excuse to `/output/entry.txt` (`$MAKEFUN_OUTPUT` overrides the
output directory for local testing). Python standard library only, no
network access, deterministic output — two runs produce byte-identical
`entry.txt`.

## Validation

`main.py` checks the entry against the competition gate before writing:
1–100 characters, not only white space, a single line, and after writing it
re-reads the file to confirm the bytes on disk match the entry exactly.
