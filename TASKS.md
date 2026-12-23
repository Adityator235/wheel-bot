# Tasks — wheel-bot

Version 0.1 · `[ ]` open · `[x]` done

- [x] **W-001** `.env` loading + `.gitignore`; keys never committed.
- [~] **W-002** `broker.py` paper options client (thin wrapper; real options
  submit left as `NotImplementedError` until wired to Alpaca options).
- [x] **W-003** `legs.py`: cash-secured put / covered call selection.
- [x] **W-004** `safety.py`: wheel-state guards, dedup, dry-run.
- [x] **W-005** `wheel.py` daily loop + decision logging.
- [x] **W-006** Tests: leg selection, guards, dedup, dry-run (8 green).