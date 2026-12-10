"""Data models for Triple Triad match records."""

from __future__ import annotations

from dataclasses import dataclass, field, asdict
from datetime import datetime, timezone

VALID_RESULTS = {"won", "lost"}
VALID_RULES = {
    "Open",
    "Elemental",
    "Same",
    "Plus",
    "SameWall",
    "PlusWall",
    "Random",
    "Chaos",
}


@dataclass
class Match:
    """A single Triple Triad match record."""

    card: str
    opponent: str
    rules: str
    result: str
    played_at: str
    notes: str = ""

    def __post_init__(self) -> None:
        if not self.card or not self.card.strip():
            raise ValueError("card is required")
        if not self.opponent or not self.opponent.strip():
            raise ValueError("opponent is required")
        if self.rules not in VALID_RULES:
            raise ValueError(f"invalid rules: {self.rules!r}")
        if self.result not in VALID_RESULTS:
            raise ValueError(f"invalid result: {self.result!r}")
        self.card = self.card.strip()
        self.opponent = self.opponent.strip()
        self.rules = self.rules.strip()
        self.result = self.result.strip()
        self.notes = (self.notes or "").strip()

    @classmethod
    def now(cls, card: str, opponent: str, rules: str, result: str, notes: str = "") -> "Match":
        played_at = datetime.now(timezone.utc).isoformat()
        return cls(card=card, opponent=opponent, rules=rules, result=result, played_at=played_at, notes=notes)

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict) -> "Match":
        return cls(
            card=data["card"],
            opponent=data["opponent"],
            rules=data["rules"],
            result=data["result"],
            played_at=data.get("played_at", ""),
            notes=data.get("notes", ""),
        )

    def is_win(self) -> bool:
        return self.result == "won"


@dataclass
class MatchBook:
    """A collection of Triple Triad matches with query helpers."""

    matches: list[Match] = field(default_factory=list)

    def add(self, match: Match) -> None:
        self.matches.append(match)

    def wins(self) -> list[Match]:
        return [m for m in self.matches if m.is_win()]

    def losses(self) -> list[Match]:
        return [m for m in self.matches if not m.is_win()]

    def by_opponent(self, opponent: str) -> list[Match]:
        return [m for m in self.matches if m.opponent.lower() == opponent.strip().lower()]

    def by_card(self, card: str) -> list[Match]:
        return [m for m in self.matches if m.card.lower() == card.strip().lower()]

    def cards_won(self) -> list[str]:
        return sorted({m.card for m in self.wins()})

    def opponents_played(self) -> list[str]:
        return sorted({m.opponent for m in self.matches})

    def win_count(self) -> int:
        return len(self.wins())

    def loss_count(self) -> int:
        return len(self.losses())

    def total_count(self) -> int:
        return len(self.matches)

    def win_rate(self) -> float:
        total = self.total_count()
        if total == 0:
            return 0.0
        return self.win_count() / total

    def matches_for_rules(self, rules: str) -> list[Match]:
        return [m for m in self.matches if m.rules == rules]
