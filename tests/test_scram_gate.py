import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "series" / "scram_sequence"))

import gate  # noqa: E402


def _chapter(t):
    for n, idx, ch in gate.chapters():
        if ch["t"] == t and n == 1:
            return n, idx, ch
    raise KeyError(t)


def test_header_and_seeding_are_enforced():
    n, idx, ch = _chapter("23:47")
    text = "# [23:47]\n" + "Nadia waited for Marcus. " * 300
    errs, _ = gate.check_bible(n, idx, ch, text)
    assert any("before the bible seeds them" in e for e in errs)


def test_wrong_header_fails():
    n, idx, ch = _chapter("23:47")
    errs, _ = gate.check_bible(n, idx, ch, "# [23:48]\n" + "Nadia ran. " * 600)
    assert any("header" in e for e in errs)


def test_em_dash_fails_house_style():
    assert gate.check_house("She ran — fast.")


def test_drafted_opening_meets_the_bible():
    n, idx, ch = _chapter("23:47")
    path = gate.path_for(n, ch)
    errs, words = gate.check_bible(n, idx, ch, path.read_text(encoding="utf-8"))
    assert errs == [] and words > 1000
