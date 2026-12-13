"""Release gate for SCRAM Sequence chapters.

Every drafted chapter must pass this before it counts as done. The gate
judges the prose against things other than the writer:

1. The bible. The header names the chapter's minute, the length is
   within range of the bible's word target, the POV character is on the
   page, nobody is named before the bible seeds them, signature lines
   only appear in the chapter the bible gives them, and the fax, if
   quoted, is quoted exactly.
2. The style meter (agents/style_meter.py), calibrated on published
   novels and fiction from 100+ models. A flagged chapter fails.
3. Vale with the Fiction package, if a `vale` binary and the styles are
   found. Error-level alerts fail; warnings are reported.
4. House style: no em-dashes or en-dashes used as dashes.

Usage:
    python3 series/scram_sequence/gate.py            # every drafted chapter
    python3 series/scram_sequence/gate.py 1 2347     # one chapter
Exit code 0 only if every checked chapter passes.
"""

import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent.parent))

import bible as B  # noqa: E402
from agents.style_meter import assess  # noqa: E402

MANUSCRIPT = HERE / "manuscript"
DEFAULT_WORDS = 900
LOW, HIGH = 0.75, 1.35
VALE = os.environ.get("VALE", shutil.which("vale") or "/tmp/vale/vale")
VALE_INI = HERE / "vale" / ".vale.ini"
CLOCK = re.compile(r"\b\d{2}:\d{2}(?::\d{2})?\b")

# Names a reader would see for each seeded entity.
SURFACE = {
    "NADIA": ["Nadia"], "MARCUS": ["Marcus"], "PRIYA": ["Priya"], "CROSS": ["Cross"],
    "ELEANOR": ["Eleanor"], "KEMI": ["Kemi", "Adeyemi"], "RHIAN": ["Rhian"], "EMER": ["Emer"],
    "TOMAS": ["Tomas"], "ACHEBE": ["Achebe"], "CROWN": ["CROWN"], "GARETH": ["Gareth"],
    "RHODRI": ["Rhodri"], "HUW": ["Huw"], "FEMI": ["Femi"], "PRICE": ["Callum", "PC Price"],
    "FRANKLEY": ["Frankley"], "CEMLYN": ["Cemlyn"],
}
FIRST_NAME = {k: v["name"].split()[-2] if v["name"].startswith(("Sgt", "PC")) else v["name"].split()[0]
              for k, v in B.CAST.items()}


def minute_key(book, t):
    h, m = map(int, t.split(":"))
    # The story crosses midnight: 23:xx sorts before 00:xx.
    return (book, (h + 1) % 24 * 60 + m if h == 23 else (h + 1) * 60 + m)


def chapters():
    for book in B.ALL_BOOKS:
        n = B.ALL_BOOKS.index(book) + 1
        for i, ch in enumerate(book, 1):
            yield n, i, ch


def path_for(n, ch):
    return MANUSCRIPT / f"book{n}" / f"{ch['t'].replace(':', '')}.md"


# Named people who are not cast members but recur in the prose.
TITLES = {"PC", "Sgt", "Dr", "DS", "DC", "Insp"}
EXTRA_NAMES = ["Matthew Cross", "Ifor Jones"]


def check_bible(n, idx, ch, text):
    errs = []
    first = text.lstrip().splitlines()[0] if text.strip() else ""
    if first.strip() != f"# [{ch['t']}]":
        errs.append(f"header must be '# [{ch['t']}]', got '{first.strip()}'")
    body = text.split("\n", 1)[1] if "\n" in text else ""
    words = len(re.findall(r"[A-Za-z0-9’']+", body))
    target = ch["words"] or DEFAULT_WORDS
    if not LOW * target <= words <= HIGH * target:
        errs.append(f"{words} words; bible target {target} (allowed {int(LOW*target)}-{int(HIGH*target)})")
    for pov in ch["pov"]:
        if FIRST_NAME[pov] not in body:
            errs.append(f"POV character {FIRST_NAME[pov]} never named")
    here = minute_key(n, ch["t"])
    for key, (bk, t) in B.FIRST_MENTION.items():
        if here < minute_key(bk, t):
            for name in SURFACE.get(key, []):
                if re.search(rf"\b{re.escape(name)}\b", body):
                    errs.append(f"names {name} before the bible seeds them ({bk}, {t})")
    full_names = [info["name"] for info in B.CAST.values()] + EXTRA_NAMES
    for full in full_names:
        parts = [w for w in full.split() if w not in TITLES]
        first_name, surname = parts[0], " ".join(parts[1:])
        for m in re.finditer(rf"\b{re.escape(first_name)} ([A-Z][a-z]+)\b", body):
            if surname and m.group(1) != surname.split()[0]:
                errs.append(f"wrong surname: '{m.group(0)}' (bible: {full})")
    for line in B.SIGNATURE_LINES:
        norm = line.replace("'", "’")
        if (line in body or norm in body) and line not in ch["beat"] and norm not in ch["beat"]:
            errs.append(f"signature line belongs to another chapter: {line}")
    if "Forty-seven words" in ch["beat"] or "FAX" in ch["uses"]:
        if B.FAX not in " ".join(body.split()):
            errs.append("the fax is quoted, but not word for word")
    return errs, words


def narration(body):
    keep = []
    for line in body.splitlines():
        letters = [c for c in line if c.isalpha()]
        quoted = line.strip().startswith(('"', '“'))
        if line.strip().startswith("`") or (not quoted and len(letters) > 3
                                            and sum(c.isupper() for c in letters) / len(letters) > 0.9):
            continue
        keep.append(line)
    return "\n".join(keep)


def check_house(body):
    errs = []
    if "—" in body or re.search(r"\s–\s", body):
        errs.append("em-dash or spaced en-dash")
    return errs


def run_vale(path):
    if not (Path(VALE).exists() and VALE_INI.exists()):
        return None
    out = subprocess.run([VALE, "--config", str(VALE_INI), "--output", "JSON", str(path)],
                         capture_output=True, text=True)
    try:
        data = json.loads(out.stdout or "{}")
    except json.JSONDecodeError:
        return {"error": out.stderr.strip()[:300]}
    alerts = [a for v in data.values() for a in v]
    return {
        "errors": [f"{a['Line']}: {a['Check']}: {a['Message']}" for a in alerts if a["Severity"] == "error"],
        "warnings": len([a for a in alerts if a["Severity"] == "warning"]),
        "top": sorted({a["Check"] for a in alerts if a["Severity"] != "suggestion"}),
    }


def gate(n, idx, ch, verbose=True):
    p = path_for(n, ch)
    text = p.read_text(encoding="utf-8")
    body = text.split("\n", 1)[1] if "\n" in text else ""
    errs, words = check_bible(n, idx, ch, text)
    errs += check_house(body)
    # Clock times are this book's furniture, not colon reveals. Mask them
    # so the colon feature measures what it was fitted to measure.
    # In-world documents (screens, printouts, the fax) are set as lines in
    # capitals or code spans. They are quoted artefacts, not narration.
    style = assess(CLOCK.sub("2347", narration(body)))
    if style["flagged"]:
        errs.append("style meter flags it as machine-like (p=%.2f): %s" % (
            style["probability"], "; ".join(r["advice"] for r in style["reasons"][:3])))
    vale = run_vale(p)
    if vale and vale.get("errors"):
        errs += [f"vale {e}" for e in vale["errors"]]
    if verbose:
        status = "PASS" if not errs else "FAIL"
        vale_note = "vale n/a" if vale is None else f"vale warnings {vale.get('warnings', '?')}"
        print(f"[{status}] Book {n} ch {idx:02d} [{ch['t']}] {words}w  style p={style['probability']:.2f}  {vale_note}")
        for e in errs:
            print(f"         - {e}")
    return not errs


def main(argv):
    todo = []
    for n, idx, ch in chapters():
        if argv and (str(n) != argv[0] or (len(argv) > 1 and ch["t"].replace(":", "") != argv[1])):
            continue
        if path_for(n, ch).exists():
            todo.append((n, idx, ch))
    if not todo:
        print("No drafted chapters found.")
        return 1
    results = [gate(*c) for c in todo]
    total = sum(1 for _ in chapters())
    words = sum(len(path_for(n, ch).read_text().split()) for n, _, ch in todo)
    print(f"\n{sum(results)}/{len(todo)} drafted chapters pass; {len(todo)}/{total} drafted; {words:,} words")
    return 0 if all(results) else 1


if __name__ == "__main__":
    import signal
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)  # quiet when piped to head
    sys.exit(main(sys.argv[1:]))
