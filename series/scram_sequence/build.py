"""Build a SCRAM Sequence book as EPUB from the gated manuscript.

Usage: python3 series/scram_sequence/build.py 1 [out.epub]
Only builds if every chapter of the book exists and passes gate.py.
Chapter headings are the bible's [HH:MM] stamps.
"""

import shutil
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT))

import bible as B  # noqa: E402
import gate as G  # noqa: E402
import typeset  # noqa: E402
from tools.epub_compiler import compile_epub  # noqa: E402


def build(n, out=None):
    chs = B.ALL_BOOKS[n - 1]
    missing = [c["t"] for c in chs if not G.path_for(n, c).exists()]
    if missing:
        raise SystemExit(f"Book {n} is missing {len(missing)} chapters, first {missing[0]}")
    failed = [c["t"] for i, c in enumerate(chs, 1) if not G.gate(n, i, c, verbose=False)]
    if failed:
        raise SystemExit(f"Book {n}: {len(failed)} chapters fail the gate: {', '.join(failed)}")
    book = B.BOOKS[n - 1]
    title = f"{B.SERIES['title']} {n}: {book['title']}"
    out = Path(out or ROOT / "books" / "scram_sequence" / f"book{n}.epub")
    with tempfile.TemporaryDirectory() as tmp:
        acts = {start: (k, name) for k, (name, start, _) in enumerate(book["acts"], 1)}
        words = ["One", "Two", "Three"]
        for i, c in enumerate(chs, 1):
            text = G.path_for(n, c).read_text(encoding="utf-8")
            body = typeset.curl(text.split("\n", 1)[1].strip())
            head = ""
            if c["t"] in acts:
                k, name = acts[c["t"]]
                head = f"# Part {words[k - 1]}: {name}\n\n"
            Path(tmp, f"chapter_{i:02d}.md").write_text(f"{head}## [{c['t']}]\n\n{body}\n", encoding="utf-8")
        return compile_epub(title, B.SERIES["author"], tmp, str(out),
                            metadata={"is_fiction": True, "year": 2027})


if __name__ == "__main__":
    print(build(int(sys.argv[1]), sys.argv[2] if len(sys.argv) > 2 else None))
