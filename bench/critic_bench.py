"""Scores the anti-slop critic against text whose origin is known.

A chapter-level critic has two jobs: pass prose a published author
wrote, and catch prose a model wrote. This reports both rates for the
pipeline's AntiSlopEditorAgent, rule by rule, so a rule that fires on
Austen as often as on GPT is visible as noise.

    python3 bench/corpus.py --fetch     # once
    python3 bench/critic_bench.py
"""

import collections
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from corpus import load  # noqa: E402
from agents.critics import AntiSlopEditorAgent  # noqa: E402


def rule_key(v):
    return v.phrase_or_pattern


def evaluate(samples, audit):
    """audit(text) -> list of rule names that fired."""
    rows = []
    for s in samples:
        fired = audit(s["text"])
        rows.append((s, set(fired)))
    return rows


SETS = (("modern", "human novels 1903-1929"), ("classic", "human novels before 1920"), ("machine", "model fiction"))


def rates(rows, split):
    out = {}
    for name, _ in SETS:
        flags = [bool(f) for s, f in rows if s["split"] == split and s["set"] == name]
        out[name] = (sum(flags) / len(flags), len(flags))
    return out


def report(rows, title):
    out = [f"## {title}", "", "Share of chapters the critic fails.", "",
           "| Split | " + " | ".join(desc for _, desc in SETS) + " |", "|---|---|---|---|"]
    for split in ("train", "test"):
        r = rates(rows, split)
        out.append(f"| {split} | " + " | ".join(f"{r[n][0]:.1%} of {r[n][1]}" for n, _ in SETS) + " |")
    out += ["", "| Rule | Modern human | Classic human | Machine |", "|---|---|---|---|"]
    counts = collections.Counter(r for _, f in rows for r in f)
    groups = {name: [f for s, f in rows if s["set"] == name] for name, _ in SETS}
    for rule, _ in counts.most_common(30):
        cells = [f"{sum(rule in f for f in groups[n]) / len(groups[n]):.1%}" for n, _ in SETS]
        out.append(f"| {rule} | " + " | ".join(cells) + " |")
    return "\n".join(out)


def baseline_audit(text):
    critic = AntiSlopEditorAgent(llm_client=None)
    return [rule_key(v) for v in critic.audit_slop(1, text)]


def style_meter_audit(text):
    from agents.style_meter import assess
    return ["Style meter"] if assess(text)["flagged"] else []


if __name__ == "__main__":
    samples = load()
    which = sys.argv[1:] or ["critic", "meter"]
    if "critic" in which:
        print(report(evaluate(samples, baseline_audit), "AntiSlopEditorAgent.audit_slop"), "\n")
    if "meter" in which:
        print(report(evaluate(samples, style_meter_audit), "Style meter alone"), "\n")
