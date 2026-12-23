# Plan — wheel-bot

Version 0.1 · **draft**

## Strategy (the wheel)

1. Sell a cash-secured put; collect premium.
2. If assigned, sell covered calls against the shares.
3. If called away, sell puts again. Repeat.

## Timing & safety

Paper only. Decide after the close; order next open. Position limits,
duplicate-order stop, dry-run default, decision logging.

## Layout (proposed)

```
wheel/
  wheel.py     # the daily loop
  legs.py      # put/call leg selection
  safety.py    # limits, dedup, dry-run
  broker.py    # thin Alpaca paper wrapper
  tests/
```

## Changelog

- v0.1 (2026-12-23) — initial plan; no code yet.
- v0.2 (2026-12-23) — core built: env, log, legs, safety, broker (thin), wheel
  loop; 8 tests green. Real options submit not wired yet (W-002).