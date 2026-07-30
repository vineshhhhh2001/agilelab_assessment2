# agilelab_assessment2

This repo contains two small programs for the assessment:

- `bank.py`: processes daily bank transactions (deposits/withdrawals), computes totals, finds highest-balance account, flags suspicious withdrawals (> $10,000), and returns final balances.
- `cricket.py`: analyzes player statistics (runs, balls, wickets), computes strike rates, finds Orange Cap (most runs) and Purple Cap (most wickets), lists players with strike rate > 150, and ranks players by runs.

There is a small CLI runner in `main.py` and unit tests in `tests/`.

Run tests:

```bash
python3 -m pytest -q
```

Run the example CLI:

```bash
python3 main.py
```
