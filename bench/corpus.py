"""Builds the labelled corpus the critic benchmark scores.

Human side: public-domain novels from 1903 to 1929 (Hemingway,
Fitzgerald, Woolf, Faulkner, Christie, Lewis, Wharton, Wodehouse,
Buchan, London, Lovecraft, Burroughs), fetched from the GITenberg
mirrors of Project Gutenberg. These are the most recent human novels
free to redistribute, and they read far closer to a modern genre
novel than Austen does. The NLTK Gutenberg sample (Austen, Chesterton,
Melville and others) is kept as a second, older human set.
Machine side: story outputs from EQ-Bench Creative Writing v3, which
holds about 96 stories from each of 100+ models.

Both sides are cut into chapter-sized samples of roughly CHUNK_WORDS
words, the unit the pipeline's critic actually judges. Groups (author
or model) are split into train and test by a hash of their name, so a
detector tuned on the train side is scored on authors and models it
has never seen.

Data is fetched once into bench/.data (git-ignored):
    python3 bench/corpus.py --fetch
"""

import argparse
import hashlib
import io
import os
import json
import re
import subprocess
import urllib.request
import zipfile
from pathlib import Path

DATA = Path(__file__).resolve().parent / ".data"
GUTENBERG_URL = "https://raw.githubusercontent.com/nltk/nltk_data/gh-pages/packages/corpora/gutenberg.zip"
EQBENCH_REPO = "https://github.com/EQ-bench/creative-writing-bench"
CHUNK_WORDS = int(os.environ.get("BENCH_CHUNK_WORDS", 3000))

# GITenberg repository -> author. Narrative fiction only.
MODERN_REPOS = {
    "The-Great-Gatsby_64317": "fitzgerald",
    "The-Sun-Also-Rises_67138": "hemingway", "A-farewell-to-arms_75201": "hemingway", "Men-without-women_69683": "hemingway",
    "Mrs-Dalloway_71865": "woolf", "The-sound-and-the-fury_75170": "faulkner",
    "The-murder-of-Roger-Ackroyd_69087": "christie", "The-Murder-on-the-Links_58866": "christie",
    "The-Secret-Adversary_1155": "christie", "The-Mysterious-Affair-at-Styles_863": "christie",
    "Babbitt_1156": "lewis", "Main-Street_543": "lewis", "The-Age-of-Innocence_541": "wharton",
    "The-Call-of-the-Wild_215": "london", "White-Fang_910": "london", "Ukridge_61507": "wodehouse",
    "Greenmantle_559": "buchan", "Huntingtower_3782": "buchan", "Prester-John_611": "buchan",
    "He_68547": "lovecraft", "Cool-air_73177": "lovecraft", "The-festival_68553": "lovecraft",
    "Jungle-Tales-of-Tarzan_106": "burroughs",
}

# Narrative prose only: verse, scripture and plays are not what the critic judges.
HUMAN_FILES = {
    "austen-emma.txt": "austen", "austen-persuasion.txt": "austen", "austen-sense.txt": "austen",
    "chesterton-ball.txt": "chesterton", "chesterton-brown.txt": "chesterton", "chesterton-thursday.txt": "chesterton",
    "melville-moby_dick.txt": "melville", "carroll-alice.txt": "carroll", "bryant-stories.txt": "bryant",
    "edgeworth-parents.txt": "edgeworth", "burgess-busterbrown.txt": "burgess",
}


def fetch():
    DATA.mkdir(parents=True, exist_ok=True)
    if not (DATA / "gutenberg").exists():
        raw = urllib.request.urlopen(GUTENBERG_URL, timeout=120).read()
        zipfile.ZipFile(io.BytesIO(raw)).extractall(DATA)
    env = {"GIT_LFS_SKIP_SMUDGE": "1", "PATH": "/usr/bin:/bin:/usr/local/bin"}
    for name in MODERN_REPOS:
        target = DATA / "modern" / name
        if not target.exists():
            subprocess.run(["git", "clone", "-q", "--depth", "1", f"https://github.com/GITenberg/{name}", str(target)],
                           check=True, env=env)
    repo = DATA / "creative-writing-bench"
    if not repo.exists():
        subprocess.run(["git", "clone", "-q", "--depth", "1", EQBENCH_REPO, str(repo)], check=True, env=env)
    runs = DATA / "creative_bench_runs.json"
    if not runs.exists():
        zipfile.ZipFile(repo / "creative_bench_runs.zip").extract("creative_bench_runs.json", DATA)


def split_of(group: str) -> str:
    return "test" if int(hashlib.md5(group.encode()).hexdigest(), 16) % 3 == 0 else "train"


def _chunk_paragraphs(paragraphs, size=CHUNK_WORDS):
    buf, words = [], 0
    for p in paragraphs:
        buf.append(p)
        words += len(p.split())
        if words >= size:
            yield "\n\n".join(buf)
            buf, words = [], 0


def _clean_gutenberg(text: str) -> list:
    text = re.sub(r"^\[.*?\]\s*", "", text, flags=re.S)  # NLTK title line
    paras = [re.sub(r"\s*\n\s*", " ", p).strip() for p in re.split(r"\n\s*\n", text)]
    # Drop chapter headings, short all-caps furniture and transcriber notes
    return [p for p in paras if len(p.split()) > 3 and not re.fullmatch(r"[A-Z0-9 .,'\-:]+", p)
            and not p.startswith(("[", "Produced by", "Transcribed"))]


def _strip_pg_boilerplate(text: str) -> str:
    start = re.search(r"\*\*\* ?START OF[^\n]*\n", text)
    end = re.search(r"\*\*\* ?END OF", text)
    return text[start.end() if start else 0:end.start() if end else len(text)]


def _modern_text(repo: Path) -> str:
    # Prefer the UTF-8 edition (-0.txt), then Latin-1 (-8.txt), then ASCII
    for suffix, enc in (("-0.txt", "utf-8"), ("-8.txt", "latin-1"), (".txt", "latin-1")):
        hits = sorted(p for p in repo.glob(f"*{suffix}") if suffix != ".txt" or re.fullmatch(r"\d+\.txt", p.name))
        if hits:
            return hits[0].read_text(encoding=enc, errors="replace")
    raise FileNotFoundError(repo)


def human_samples():
    for name, author in MODERN_REPOS.items():
        text = _strip_pg_boilerplate(_modern_text(DATA / "modern" / name))
        chunks = list(_chunk_paragraphs(_clean_gutenberg(text)))
        # The first chunk carries title pages, copyright and contents lists
        for i, chunk in enumerate(chunks[1:] if len(chunks) > 1 else chunks, start=1):
            yield {"id": f"{name}#{i}", "label": 0, "group": author, "split": split_of(author),
                   "set": "modern", "text": chunk}
    for name, author in HUMAN_FILES.items():
        text = (DATA / "gutenberg" / name).read_text(encoding="latin-1")
        for i, chunk in enumerate(_chunk_paragraphs(_clean_gutenberg(text))):
            yield {"id": f"{name}#{i}", "label": 0, "group": author, "split": split_of(author),
                   "set": "classic", "text": chunk}


def machine_samples():
    runs = json.loads((DATA / "creative_bench_runs.json").read_text())
    for run in runs.values():
        model = run["test_model"]
        paragraphs = []
        for iteration in sorted(run["creative_tasks"], key=int):
            for pid in sorted(run["creative_tasks"][iteration], key=int):
                task = run["creative_tasks"][iteration][pid]
                for result in (task.get("results_by_modifier") or {}).values():
                    response = (result or {}).get("model_response") or ""
                    for p in re.split(r"\n\s*\n", response):
                        p = p.strip()
                        # Headings and scene-break glyphs are formatting, not prose
                        if p and not p.startswith("#") and len(p.split()) > 1:
                            paragraphs.append(p)
        for i, chunk in enumerate(_chunk_paragraphs(paragraphs)):
            yield {"id": f"{model}#{i}", "label": 1, "group": model, "split": split_of(model),
                   "set": "machine", "text": chunk}


def load(cache=True):
    path = DATA / f"corpus_{CHUNK_WORDS}.jsonl"
    if cache and path.exists():
        return [json.loads(l) for l in path.read_text().splitlines()]
    samples = list(human_samples()) + list(machine_samples())
    path.write_text("\n".join(json.dumps(s) for s in samples))
    return samples


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--fetch", action="store_true")
    args = parser.parse_args()
    if args.fetch:
        fetch()
    samples = load(cache=False)
    for split in ("train", "test"):
        for name in ("modern", "classic", "machine"):
            sub = [s for s in samples if s["split"] == split and s["set"] == name]
            groups = sorted({s["group"] for s in sub})
            print(f"{split:5} {name:7} {len(sub):5} samples from {len(groups)} groups"
                  + (f": {', '.join(groups)}" if name != "machine" else ""))
