import json
import re
import unittest
from pathlib import Path

from agents import style_meter
from agents.critics import AntiSlopEditorAgent, MasterAdversarialReviewer
from agents.book_reviewer import BookReviewer
from schemas.models import AntiSlopViolation, RevisionBrief

FIXTURES = Path(__file__).parent / "fixtures"


def hemingway() -> str:
    text = (FIXTURES / "sun_also_rises_excerpt.md").read_text(encoding="utf-8")
    return re.sub(r"<!--.*?-->", "", text, flags=re.S).strip()


# Built from the tells the meter measures; a unit fixture, not a sample of real model output.
TELLS = (
    "Something shifted in the air: the kind of quiet that felt like a held breath. "
    "She leaned against the railing, her heart pounding like a drum, as if the night itself were listening. "
    "It was not just a door, but a promise.\n\n"
    "He nodded. The way he looked at her was something she could not name.\n\n"
)


class TestStyleMeter(unittest.TestCase):
    def test_model_file_matches_features(self):
        model = style_meter.load_model()
        self.assertEqual(model["features"], list(style_meter.FEATURES))
        for key in ("mean", "scale", "weights", "human_range"):
            self.assertEqual(set(model[key]), set(style_meter.FEATURES))

    def test_lexicon_is_attributed(self):
        data = json.loads((Path(style_meter.__file__).parent / "data" / "slop_lexicon.json").read_text())
        self.assertIn("Apache-2.0", data["license"])
        self.assertGreater(len(data["phrases"]), 400)

    def test_deterministic(self):
        text = hemingway()
        self.assertEqual(style_meter.assess(text), style_meter.assess(text))

    def test_published_prose_passes(self):
        verdict = style_meter.assess(hemingway())
        self.assertFalse(verdict["flagged"])
        self.assertLess(verdict["probability"], 0.2)

    def test_dense_tells_are_flagged_with_advice(self):
        verdict = style_meter.assess(TELLS * 30)
        self.assertTrue(verdict["flagged"])
        features = {r["feature"] for r in verdict["reasons"]}
        self.assertTrue({"something", "similes", "colons"} <= features)
        self.assertTrue(all(r["advice"] for r in verdict["reasons"]))

    def test_lexicon_counts_multiword_phrases(self):
        hits = style_meter.lexicon_hits("It was a testament to her nerve. A testament to all of it.")
        self.assertEqual(hits["testament to"], 2)


class TestCriticUsesMeter(unittest.TestCase):
    def setUp(self):
        self.critic = AntiSlopEditorAgent(llm_client=None)

    def test_short_text_is_not_judged(self):
        self.assertEqual(self.critic.audit_style(TELLS), [])

    def test_published_chapter_passes_whole_audit(self):
        self.assertEqual(self.critic.audit_slop(1, hemingway()), [])

    def test_machine_like_chapter_fails_with_named_features(self):
        violations = self.critic.audit_style(TELLS * 30)
        self.assertTrue(violations)
        self.assertTrue(all(v.phrase_or_pattern.startswith(AntiSlopEditorAgent.STYLE_PREFIX) for v in violations))

    def test_style_notes_target_the_machine_like_scene(self):
        scenes = [hemingway(), TELLS * 30]
        violations = self.critic.audit_style("\n\n".join(scenes))
        notes = MasterAdversarialReviewer._mechanical_scene_notes(scenes, violations)
        self.assertTrue(notes)
        self.assertEqual({n.scene for n in notes}, {2})


class TestReleaseReport(unittest.TestCase):
    def test_report_shows_machine_likeness(self):
        import tempfile
        briefs = {1: RevisionBrief(chapter_number=1, craft_score=8.5, style_probability=0.12),
                  2: RevisionBrief(chapter_number=2, craft_score=8.0)}
        result = {"ready": True, "blockers": [], "total_words": 1000, "chapters": 2,
                  "average_craft_score": 8.25, "lowest_craft_score": 8.0, "arc_score": 8.0}
        with tempfile.TemporaryDirectory() as d:
            path = BookReviewer.write_report(result, "T", briefs, d)
            text = Path(path).read_text()
        self.assertIn("| 1 | 8.5 | 12% | yes |", text)
        self.assertIn("| 2 | 8.0 | n/a | yes |", text)


if __name__ == "__main__":
    unittest.main()
