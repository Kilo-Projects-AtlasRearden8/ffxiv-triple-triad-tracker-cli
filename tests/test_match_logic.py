"""Tests for Triple Triad match logic."""

import os
import tempfile

import pytest

from triple_triad.models import Match, MatchBook, VALID_RESULTS, VALID_RULES
from triple_triad.storage import Storage


def test_match_creation_and_win_flag():
    match = Match.now(card="Cactuar", opponent="Punchtard", rules="Open", result="won")
    assert match.card == "Cactuar"
    assert match.opponent == "Punchtard"
    assert match.rules == "Open"
    assert match.result == "won"
    assert match.is_win() is True
    assert match.played_at


def test_match_normalizes_whitespace():
    match = Match.now(card="  Cactuar  ", opponent="  Punchtard  ", rules="Open", result="won")
    assert match.card == "Cactuar"
    assert match.opponent == "Punchtard"


def test_match_rejects_invalid_result():
    with pytest.raises(ValueError):
        Match.now(card="Cactuar", opponent="Punchtard", rules="Open", result="maybe")


def test_match_rejects_invalid_rules():
    with pytest.raises(ValueError):
        Match.now(card="Cactuar", opponent="Punchtard", rules="MadeUp", result="won")


def test_match_rejects_empty_card():
    with pytest.raises(ValueError):
        Match.now(card="", opponent="Punchtard", rules="Open", result="won")


def test_match_to_and_from_dict_roundtrip():
    match = Match.now(card="Cactuar", opponent="Punchtard", rules="Open", result="won", notes="Gridania")
    restored = Match.from_dict(match.to_dict())
    assert restored.card == match.card
    assert restored.opponent == match.opponent
    assert restored.rules == match.rules
    assert restored.result == match.result
    assert restored.notes == match.notes
    assert restored.played_at == match.played_at


def test_matchbook_wins_losses_and_rates():
    book = MatchBook()
    book.add(Match.now(card="Cactuar", opponent="Punchtard", rules="Open", result="won"))
    book.add(Match.now(card="Goblin", opponent="Punchtard", rules="Elemental", result="lost"))
    book.add(Match.now(card="Bomb", opponent="Mascotte", rules="Open", result="won"))

    assert book.total_count() == 3
    assert book.win_count() == 2
    assert book.loss_count() == 1
    assert abs(book.win_rate() - (2 / 3)) < 1e-9
    assert book.cards_won() == ["Bomb", "Cactuar"]
    assert book.opponents_played() == ["Mascotte", "Punchtard"]
    assert len(book.by_opponent("Punchtard")) == 2
    assert len(book.by_card("Cactuar")) == 1
    assert len(book.matches_for_rules("Open")) == 2


def test_matchbook_empty_win_rate_is_zero():
    book = MatchBook()
    assert book.win_rate() == 0.0


def test_storage_round_trip(tmp_path):
    path = os.path.join(str(tmp_path), "matches.json")
    storage = Storage(path)
    book = MatchBook()
    book.add(Match.now(card="Cactuar", opponent="Punchtard", rules="Open", result="won"))
    storage.save(book)

    loaded = storage.load()
    assert loaded.total_count() == 1
    assert loaded.matches[0].card == "Cactuar"
    assert loaded.matches[0].result == "won"


def test_storage_missing_file_returns_empty_book(tmp_path):
    path = os.path.join(str(tmp_path), "does-not-exist.json")
    storage = Storage(path)
    book = storage.load()
    assert book.total_count() == 0
