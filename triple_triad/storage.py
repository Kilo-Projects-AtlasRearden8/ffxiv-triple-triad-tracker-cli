"""Local JSON storage for Triple Triad match books."""

from __future__ import annotations

import json
import os
from typing import List

from .models import Match, MatchBook


class Storage:
    """Reads and writes match books to a local JSON file."""

    def __init__(self, path: str) -> None:
        self.path = path

    def load(self) -> MatchBook:
        if not os.path.exists(self.path):
            return MatchBook()
        with open(self.path, "r", encoding="utf-8") as handle:
            raw = json.load(handle)
        matches = [Match.from_dict(item) for item in raw]
        return MatchBook(matches=matches)

    def save(self, book: MatchBook) -> None:
        directory = os.path.dirname(os.path.abspath(self.path))
        if directory and not os.path.exists(directory):
            os.makedirs(directory, exist_ok=True)
        data: List[dict] = [match.to_dict() for match in book.matches]
        with open(self.path, "w", encoding="utf-8") as handle:
            json.dump(data, handle, indent=2)
