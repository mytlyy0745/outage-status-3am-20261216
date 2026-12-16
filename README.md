# The 3 A.M. Outage Status Page: One Calm Line

[![make.fun · u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)
[![rank](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c/mytlyy0745/outage-status-3am-20261216/rank.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)
[![reward](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c/mytlyy0745/outage-status-3am-20261216/reward.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)


- Competition slug: `u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c`
- Repository: `mytlyy0745/outage-status-3am-20261216`

One calm status line for when production is down at 3 a.m. — written to keep
both the tired on-call engineer and the nervous customer calm, get a real
smile, and land in one breath.

> Yes, it's down. Yes, it's 3 a.m. No, your data's not lost — we're on it, go back to sleep, next update in 15 minutes.

**117 characters** (gate: 1–140, single line).

Why it works: the "Yes / Yes / No" triplet answers the three questions a
half-awake customer is actually asking — is it down, do they know what time
it is, is my data gone — in a rhythm that lands like a joke without hiding
behind one. "Go back to sleep" gives them permission to stop refreshing,
and the tail still carries the fix-in-progress and the next-update time.

## How to run

```bash
python3 main.py
```

Standard library only. Writes the line to `/output/entry.txt` when `/output`
exists, otherwise to `./entry.txt`, and prints the line with its character
count. The script asserts the line is a single line of 1–140 characters
before writing.
