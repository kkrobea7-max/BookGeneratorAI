"""The SCRAM Sequence bible must stay contradiction-free, and its checker must catch planted errors."""
import copy
import importlib
import os
import sys

HERE = os.path.join(os.path.dirname(__file__), "..", "series", "scram_sequence")
sys.path.insert(0, os.path.abspath(HERE))

import bible  # noqa: E402
import check  # noqa: E402


def fresh_check():
    importlib.reload(check)
    check.ERRORS.clear()
    return check


def test_bible_passes():
    c = fresh_check()
    c.run()
    assert c.ERRORS == []


def test_catches_impossible_drive(monkeypatch):
    moves = [m if not (m[0] == "NADIA" and m[1] == "01:29") else ("NADIA", "01:29", "DIN.CONTROL", "01:50", "CEM.ECP", "car") for m in bible.MOVES]
    monkeypatch.setattr(bible, "MOVES", moves)
    c = fresh_check()
    c.check_places()
    assert any("needs 40" in e for e in c.ERRORS)


def test_catches_knowledge_leak(monkeypatch):
    learns = [l for l in bible.LEARNS if l[:2] != ("HB22", "NADIA")] + [("HB22", "NADIA", "02:30")]
    monkeypatch.setattr(bible, "LEARNS", learns)
    c = fresh_check()
    c.check_knowledge()
    assert any("HB22" in e for e in c.ERRORS)


def test_catches_wrong_pull_time(monkeypatch):
    events = [("02:35:03",) + e[1:] if e[:3] == ("02:35:25", "HAND", "CEM") else
              ("02:35:58",) + e[1:] if e[:3] == ("02:36:19", "KILL", "CEM") else e for e in bible.EVENTS]
    monkeypatch.setattr(bible, "EVENTS", events)
    c = fresh_check()
    c.check_sable()
    assert any("LAST_STAND" in e for e in c.ERRORS)


def test_catches_unseeded_hero(monkeypatch):
    fm = dict(bible.FIRST_MENTION)
    fm["KEMI"] = (3, "02:05")
    monkeypatch.setattr(bible, "FIRST_MENTION", fm)
    c = fresh_check()
    c.check_seeding()
    assert any("KEMI" in e for e in c.ERRORS)
