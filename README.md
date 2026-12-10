# Triple Triad Tracker

A local-first Python CLI for FFXIV players to track Triple Triad cards won, opponents, and rules matches. Stores match history in local JSON and exports to CSV. No account, no network, no game assets.

Built by **Asdale Dynamics, LLC** — a fan project for the FFXIV community.

## Usage

Install the package:

```bash
pip install .
```

Record a match you won:

```bash
triple_triad add --card "Cactuar" --opponent "Punchtard" --rules Open --result won --notes "Gridania session"
```

Record a match you lost:

```bash
triple_triad add --card "Bomb" --opponent "Mascotte" --rules Elemental --result lost
```

List all matches:

```bash
triple_triad list
```

List only wins against a specific opponent:

```bash
triple_triad list --opponent "Punchtard" --result won
```

Show win/loss summary:

```bash
triple_triad stats
```

Export matches to CSV for spreadsheets:

```bash
triple_triad export-csv --out triple_triad_matches.csv
```

Run the tests:

```bash
pytest
```

## Features

- Record Triple Triad matches with card, opponent, rules, result, and notes
- Local JSON storage (no account, no network)
- List and filter matches by opponent, result, or rules
- Win/loss statistics and win rate
- CSV export for spreadsheets
- Automated tests for match logic
- MIT licensed

## Rules supported

Open, Elemental, Same, Plus, SameWall, PlusWall, Random, Chaos.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.

This is an unofficial fan project. Not affiliated with or endorsed by Square Enix. No game assets are included.
