# STATUS

## What was built

A local-first Python CLI for FFXIV players to track Triple Triad cards won, opponents, and rules matches.

Files:
- `triple_triad/__init__.py` — package exports
- `triple_triad/models.py` — `Match` and `MatchBook` data models with validation and query helpers
- `triple_triad/storage.py` — `Storage` for local JSON read/write
- `triple_triad/cli.py` — CLI with `add`, `list`, `stats`, `export-csv` commands
- `tests/test_match_logic.py` — 10 tests for match logic and storage round-trips
- `pyproject.toml` — package metadata and console script entry point
- `LICENSE` — MIT License, copyright Asdale Dynamics, LLC
- `README.md` — usage with copy-paste commands
- `idea.md` — idea record with VERDICT: BUILD

## How to run it

```bash
# Install
pip install .

# Record a match
triple_triad add --card "Cactuar" --opponent "Punchtard" --rules Open --result won --notes "Gridania session"

# List matches
triple_triad list

# Show stats
triple_triad stats

# Export to CSV
triple_triad export-csv --out triple_triad_matches.csv

# Run tests
pytest
```

## Verification results

- `pytest`: 10 passed
- CLI end-to-end (`add`, `stats`, `export-csv`): works, CSV output correct
- No stubs, TODOs, or placeholder content
- No `.github/workflows` files
- No secrets, API keys, or personal data in files
- LICENSE copyright line: `Copyright (c) 2026 Asdale Dynamics, LLC`
- README credits Asdale Dynamics, LLC

## Known gaps

- Packaging install was not verified via `pip install .` in this sandbox due to PEP 668 externally-managed Python; the package entry point is defined in `pyproject.toml` and the CLI was verified via `python3 -m triple_triad.cli`.
- Storage file path defaults to `triple_triad_matches.json` in the current working directory.
