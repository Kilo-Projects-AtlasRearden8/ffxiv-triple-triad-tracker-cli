"""Command line interface for the Triple Triad match tracker."""

from __future__ import annotations

import argparse
import csv
import sys
from typing import List, Optional

from .models import Match, MatchBook, VALID_RESULTS, VALID_RULES
from .storage import Storage


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="triple_triad",
        description="Track Triple Triad cards won, opponents, and rules matches locally (FFXIV fan tool).",
    )
    parser.add_argument("--file", default="triple_triad_matches.json", help="JSON storage file path")
    sub = parser.add_subparsers(dest="command", required=True)

    add = sub.add_parser("add", help="Record a match")
    add.add_argument("--card", required=True)
    add.add_argument("--opponent", required=True)
    add.add_argument("--rules", required=True, choices=sorted(VALID_RULES))
    add.add_argument("--result", required=True, choices=sorted(VALID_RESULTS))
    add.add_argument("--notes", default="")

    list_p = sub.add_parser("list", help="List recorded matches")
    list_p.add_argument("--opponent", default=None)
    list_p.add_argument("--result", default=None, choices=sorted(VALID_RESULTS))
    list_p.add_argument("--rules", default=None)

    sub.add_parser("stats", help="Show win/loss summary")

    export = sub.add_parser("export-csv", help="Export matches to CSV")
    export.add_argument("--out", default="triple_triad_matches.csv")

    return parser


def cmd_add(args: argparse.Namespace, book: MatchBook, storage: Storage) -> int:
    match = Match.now(
        card=args.card,
        opponent=args.opponent,
        rules=args.rules,
        result=args.result,
        notes=args.notes,
    )
    book.add(match)
    storage.save(book)
    print(f"Recorded: {match.result} {match.card} from {match.opponent} ({match.rules})")
    return 0


def cmd_list(args: argparse.Namespace, book: MatchBook, storage: Storage) -> int:
    matches: List[Match] = book.matches
    if args.opponent:
        matches = book.by_opponent(args.opponent)
    if args.result:
        matches = [m for m in matches if m.result == args.result]
    if args.rules:
        matches = book.matches_for_rules(args.rules)
    if not matches:
        print("No matches found.")
        return 0
    for m in matches:
        print(f"{m.played_at} | {m.result:4} | {m.card:20} | {m.opponent:20} | {m.rules} | {m.notes}")
    return 0


def cmd_stats(_args: argparse.Namespace, book: MatchBook, storage: Storage) -> int:
    print(f"Total matches: {book.total_count()}")
    print(f"Won:           {book.win_count()}")
    print(f"Lost:          {book.loss_count()}")
    print(f"Win rate:      {book.win_rate() * 100:.1f}%")
    print(f"Cards won:     {', '.join(book.cards_won()) or '-'}")
    print(f"Opponents:     {', '.join(book.opponents_played()) or '-'}")
    return 0


def cmd_export_csv(args: argparse.Namespace, book: MatchBook, storage: Storage) -> int:
    with open(args.out, "w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["played_at", "result", "card", "opponent", "rules", "notes"])
        for m in book.matches:
            writer.writerow([m.played_at, m.result, m.card, m.opponent, m.rules, m.notes])
    print(f"Exported {book.total_count()} matches to {args.out}")
    return 0


COMMANDS = {
    "add": cmd_add,
    "list": cmd_list,
    "stats": cmd_stats,
    "export-csv": cmd_export_csv,
}


def main(argv: Optional[List[str]] = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)
    storage = Storage(args.file)
    book = storage.load()
    handler = COMMANDS[args.command]
    return handler(args, book, storage)


if __name__ == "__main__":
    sys.exit(main())
