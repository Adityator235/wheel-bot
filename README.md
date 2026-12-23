# wheel-bot

A paper-trading bot for the **options wheel** strategy (sell cash-secured puts,
sell covered calls, repeat). It is a separate project from the trend-following
study; see [trendlab](https://github.com/Adityator235/trendlab).

Status: **planned** — governance and plan first, code after (plan-before-build).

## Market problem

The wheel monetizes the premium sellers collect on option income; this repo's
job is to run it on paper, safely, and explainably.

## Limits

Paper only. Options are more complex than stocks; simple stock trades live in
the trendlab repo.