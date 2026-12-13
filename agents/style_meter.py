"""Measures how far a chapter's style sits from published human fiction.

The phrase lists in the anti-slop critic catch a fifth of machine
chapters at best, and its rhythm rules fail more published novels than
they pass. This meter replaces guesswork with a measurement: thirteen style
features, each a rate per chapter, combined by a logistic model fitted
on human novels and on fiction from 100+ language models, then checked
on authors and models it never saw (see bench/README.md).

Every feature is something a reviser can act on, and each verdict
names the features that pushed it, with the human range for comparison.
Punctuation that only dates a text (semicolons, exclamation marks,
dashes, which Gutenberg transcribes as "--") is left out on purpose: the human reference is 1903-1929 fiction, and the
meter must not reward a book for sounding old.

Stdlib only and deterministic. Parameters live in style_model.json and
are refitted with bench/train_style_meter.py.
"""

import json
import math
import re
import statistics
from collections import Counter
from functools import lru_cache
from pathlib import Path
from typing import Dict, List, Tuple

_DATA = Path(__file__).resolve().parent / "data"
_WORD = re.compile(r"[a-z]+(?:['’][a-z]+)?")
_SENTENCE_END = re.compile(r'(?<=[.!?])["”’]?\s+')
_QUOTED = re.compile(r'["“][^"”]*["”]')
# "not just a door, but a promise": the antithesis models lean on
_NOT_BUT = re.compile(r"\bnot (?:just |only |merely |simply )?[^.!?,;\n]{1,40}, but\b", re.I)
_SIMILE = re.compile(r"\b(?:like a|like an|as if|as though)\b")
_SOMETHING = re.compile(r"\bsomething\b")
_THE_WAY = re.compile(r"\bthe way\b")
_SAID = re.compile(r"\bsaid\b")

FEATURES = {
    "lexicon": "Words and phrases models overuse, per 1,000 words",
    "colons": "Colons per 1,000 words",
    "not_but": "'Not X, but Y' constructions per 1,000 words",
    "sentence_length": "Mean words per sentence",
    "paragraph_length": "Mean words per paragraph",
    "one_sentence_paragraphs": "Share of paragraphs that are a single sentence",
    "dialogue": "Share of words inside quotation marks",
    "length_variation": "Spread of sentence lengths (standard deviation / mean)",
    "questions": "Question marks per 1,000 words",
    "similes": "'Like a', 'as if' and 'as though' per 1,000 words",
    "something": "'Something' per 1,000 words",
    "the_way": "'The way' per 1,000 words",
    "said": "'Said' per 1,000 words",
}

# What to do when a feature sits on the machine side of the human range.
ADVICE = {
    ("lexicon", 1): "Replace the listed words with the specific thing each one stands in for.",
    ("colons", 1): "Cut colon reveals ('One thing was clear: ...'); state the thing.",
    ("not_but", 1): "State what the thing is instead of what it is not.",
    ("sentence_length", -1): "Join choppy fragments; let more sentences carry a full thought.",
    ("sentence_length", 1): "Break up the longest sentences.",
    ("paragraph_length", -1): "Let paragraphs develop; merge runs of one-line paragraphs.",
    ("paragraph_length", 1): "Split the longest paragraphs at their turns.",
    ("one_sentence_paragraphs", -1): "Use a one-line paragraph where a beat needs to land alone.",
    ("one_sentence_paragraphs", 1): "Merge one-line paragraphs; save the device for real emphasis.",
    ("dialogue", -1): "Dramatise more of the scene in dialogue instead of summary.",
    ("dialogue", 1): "Ground the dialogue in action and setting.",
    ("length_variation", -1): "Vary sentence length more.",
    ("length_variation", 1): "Even out the rhythm where it lurches.",
    ("questions", 1): "Cut rhetorical questions in narration.",
    ("similes", 1): "Cut most similes; keep the one that shows something no plain statement could.",
    ("something", 1): "Name the thing instead of 'something' ('something shifted' says nothing).",
    ("the_way", 1): "Replace 'the way he...' constructions with the action itself.",
    ("said", -1): "Use plain 'said' tags where a tag is needed, instead of action beats and fancy verbs.",
    ("said", 1): "Drop tags the reader does not need.",
}


@lru_cache(maxsize=1)
def _lexicon() -> Tuple[frozenset, Dict[str, List[List[str]]]]:
    phrases = json.loads((_DATA / "slop_lexicon.json").read_text())["phrases"]
    single = frozenset(p for p in phrases if " " not in p)
    multi: Dict[str, List[List[str]]] = {}
    for p in phrases:
        if " " in p:
            parts = p.split()
            multi.setdefault(parts[0], []).append(parts)
    return single, multi


@lru_cache(maxsize=1)
def load_model() -> dict:
    return json.loads((_DATA / "style_model.json").read_text())


def lexicon_hits(text: str) -> Counter:
    single, multi = _lexicon()
    tokens = _WORD.findall(text.lower().replace("’", "'"))
    hits = Counter()
    for i, tok in enumerate(tokens):
        if tok in single:
            hits[tok] += 1
        for parts in multi.get(tok, ()):
            if tokens[i:i + len(parts)] == parts:
                hits[" ".join(parts)] += 1
    return hits


def _prose(text: str) -> str:
    lines = [l for l in text.splitlines() if not l.lstrip().startswith("#")]
    return "\n".join(lines)


def measure(text: str) -> Dict[str, float]:
    text = _prose(text)
    lower = text.lower()
    words = max(len(_WORD.findall(lower)), 1)
    per_k = 1000 / words
    sentences = [s for s in _SENTENCE_END.split(text) if s.strip()] or [text]
    lengths = [len(s.split()) for s in sentences]
    paragraphs = [p for p in re.split(r"\n\s*\n", text) if p.strip()] or [text]
    mean_len = statistics.mean(lengths)
    return {
        "lexicon": sum(lexicon_hits(text).values()) * per_k,
        "colons": text.count(":") * per_k,
        "not_but": len(_NOT_BUT.findall(text)) * per_k,
        "sentence_length": mean_len,
        "paragraph_length": statistics.mean(len(p.split()) for p in paragraphs),
        "one_sentence_paragraphs": sum(len(_SENTENCE_END.split(p.strip())) == 1 for p in paragraphs) / len(paragraphs),
        "dialogue": sum(len(q.split()) for q in _QUOTED.findall(text)) / words,
        "length_variation": statistics.pstdev(lengths) / mean_len if mean_len else 0.0,
        "questions": text.count("?") * per_k,
        "similes": len(_SIMILE.findall(lower)) * per_k,
        "something": len(_SOMETHING.findall(lower)) * per_k,
        "the_way": len(_THE_WAY.findall(lower)) * per_k,
        "said": len(_SAID.findall(lower)) * per_k,
    }


def _logit(features: Dict[str, float], model: dict) -> Tuple[float, Dict[str, float]]:
    contributions = {}
    for name in model["features"]:
        z = (math.log1p(features[name]) - model["mean"][name]) / model["scale"][name]
        contributions[name] = model["weights"][name] * z
    return model["bias"] + sum(contributions.values()), contributions


def assess(text: str, model: dict = None) -> dict:
    """Returns the machine-likeness verdict for one chapter.

    probability is the model's estimate that the text came from a
    language model; flagged is True above the threshold fitted to fail
    at most 5% of the human training chapters. reasons lists the
    features that pushed the score up, largest first.
    """
    model = model or load_model()
    features = measure(text)
    logit, contributions = _logit(features, model)
    reasons = []
    for name, push in sorted(contributions.items(), key=lambda kv: -kv[1]):
        if push <= 0.25:
            break
        lo, mid, hi = model["human_range"][name]
        value = features[name]
        direction = 1 if value > hi else -1
        if lo <= value <= hi or (name, direction) not in ADVICE:
            continue
        reasons.append({
            "feature": name,
            "value": round(value, 2),
            "human_range": [lo, hi],
            "human_median": mid,
            "advice": ADVICE[(name, direction)],
        })
    return {
        "probability": round(1 / (1 + math.exp(-logit)), 3),
        "flagged": logit > model["threshold"],
        "features": {k: round(v, 3) for k, v in features.items()},
        "reasons": reasons,
        "top_lexicon": lexicon_hits(_prose(text)).most_common(8),
    }
