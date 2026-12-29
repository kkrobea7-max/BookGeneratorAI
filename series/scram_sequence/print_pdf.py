"""Build a print-ready interior PDF for a SCRAM Sequence book.

Usage: python3 series/scram_sequence/print_pdf.py <n> <out.pdf>

Trim 5.5 x 8.5 in, no bleed, EB Garamond (SIL OFL, embedded by Chromium).
Mirrored margins with a 0.75 in gutter, which clears KDP's minimum for any
page count up to 500. Running heads: author on the left page, book title on
the right. Only builds if every chapter passes gate.py, like build.py.
Needs Node with Playwright and a Chromium new enough for @page margin boxes.
"""

import json
import subprocess
import sys
import tempfile
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT))

import bible as B  # noqa: E402
import gate as G  # noqa: E402
import typeset  # noqa: E402
from generator.docx_compiler import copyright_lines  # noqa: E402
from tools.epub_compiler import markdown_to_xhtml  # noqa: E402

FONTS = HERE / "print" / "fonts"
RANGES = {
    "latin": "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,"
             "U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD",
    "latin-ext": "U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+1E00-1E9F,"
                 "U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF",
    "greek": "U+0370-0377,U+037A-037F,U+0384-038A,U+038C,U+038E-03A1,U+03A3-03FF",
}


def font_faces():
    out = []
    for subset, rng in RANGES.items():
        for weight in (400, 700):
            for style in ("normal", "italic"):
                f = FONTS / f"eb-garamond-{subset}-{weight}-{style}.woff2"
                if not f.exists():
                    continue
                out.append(
                    f"@font-face {{ font-family: 'Book'; font-weight: {weight}; font-style: {style}; "
                    f"src: url('{f.as_uri()}') format('woff2'); unicode-range: {rng}; }}")
    return "\n".join(out)


def css(book_title, author):
    return font_faces() + f"""
@page {{ size: 5.5in 8.5in; margin: 0.7in 0.6in 0.75in 0.75in;
  @bottom-center {{ content: counter(page); font: 10pt 'Book'; }} }}
@page :left {{ margin-left: 0.6in; margin-right: 0.75in;
  @top-center {{ content: "{author.upper()}"; font: 8.5pt 'Book'; letter-spacing: 0.12em; }} }}
@page :right {{ margin-left: 0.75in; margin-right: 0.6in;
  @top-center {{ content: "{book_title.upper()}"; font: 8.5pt 'Book'; letter-spacing: 0.12em; }} }}
@page front {{ @top-center {{ content: none; }} @bottom-center {{ content: none; }} }}
@page opener {{ @top-center {{ content: none; }} }}
html {{ font-family: 'Book', 'DejaVu Serif', serif; font-size: 11pt; line-height: 1.38; color: #000;
  hyphens: auto; -webkit-hyphens: auto; font-variant-ligatures: common-ligatures; }}
body {{ margin: 0; }}
.front {{ page: front; break-after: page; text-align: center; }}
.half {{ padding-top: 2.2in; font-size: 18pt; letter-spacing: 0.06em; }}
.tp-series {{ padding-top: 1.6in; font-size: 11pt; letter-spacing: 0.25em; text-transform: uppercase; }}
.tp-title {{ font-size: 30pt; margin: 0.25in 0 0.1in; }}
.tp-num {{ font-size: 11pt; font-style: italic; }}
.tp-author {{ margin-top: 1.6in; font-size: 14pt; letter-spacing: 0.15em; text-transform: uppercase; }}
.legal {{ text-align: left; padding-top: 4.2in; font-size: 8.5pt; line-height: 1.35; }}
.legal p {{ margin: 0 0 0.6em; text-indent: 0; }}
.epigraph {{ padding-top: 2.4in; font-style: italic; padding-left: 0.4in; padding-right: 0.4in; }}
section.part {{ page: opener; break-before: right; text-align: center; padding-top: 2.6in; }}
section.part h1 {{ font-weight: 400; font-size: 20pt; letter-spacing: 0.08em; margin: 0; }}
section.part + section.chapter {{ break-before: right; }}
section.chapter {{ break-before: page; }}
h2.chapter-title {{ font-weight: 400; font-size: 17pt; letter-spacing: 0.1em;
  text-align: center; margin: 1.1in 0 0.45in; break-after: avoid; }}
p {{ margin: 0; text-indent: 1.4em; text-align: justify; orphans: 2; widows: 2; }}
p.lead {{ text-indent: 0; }}
p.lead::first-line {{ font-variant-caps: small-caps; letter-spacing: 0.03em; }}
hr.scene {{ border: 0; margin: 0.9em 0; text-align: center; break-after: avoid; }}
hr.scene::after {{ content: "*  *  *"; font-size: 10pt; }}
code {{ font-family: 'DejaVu Sans Mono', monospace; font-size: 8.3pt; }}
p.display {{ text-indent: 0; text-align: left; margin: 0.4em 0 0.4em 1.4em; }}
pre {{ font-family: 'DejaVu Sans Mono', monospace; font-size: 7.6pt; line-height: 1.35;
  margin: 0.6em 0 0.6em 0.2in; white-space: pre-wrap; break-inside: avoid; }}
em {{ font-style: italic; }}
"""


def chapter_html(md):
    html = markdown_to_xhtml(md)
    # In-world display lines are whole paragraphs of code: set them flush, not indented.
    import re
    return re.sub(r'<p( class="lead")?><code>(.*?)</code></p>',
                  r'<p class="display"><code>\2</code></p>', html)


def build_html(n):
    chs = B.ALL_BOOKS[n - 1]
    missing = [c["t"] for c in chs if not G.path_for(n, c).exists()]
    if missing:
        raise SystemExit(f"Book {n} is missing {len(missing)} chapters, first {missing[0]}")
    failed = [c["t"] for i, c in enumerate(chs, 1) if not G.gate(n, i, c, verbose=False)]
    if failed:
        raise SystemExit(f"Book {n}: {len(failed)} chapters fail the gate: {', '.join(failed)}")
    book = B.BOOKS[n - 1]
    author = B.SERIES["author"]
    title = book["title"]
    full = f"{B.SERIES['title']} {n}: {title}"
    words = ["One", "Two", "Three"]
    acts = {start: (k, name) for k, (name, start, _) in enumerate(book["acts"], 1)}
    legal = "".join(f"<p>{escape(x)}</p>" for x in copyright_lines(full, author, "English",
                                                                 {"is_fiction": True, "year": 2027}))
    parts = [
        f'<div class="front half">{escape(title)}</div>',
        '<div class="front"></div>',
        f'<div class="front"><div class="tp-series">{escape(B.SERIES["title"])}</div>'
        f'<div class="tp-title">{escape(title)}</div>'
        f'<div class="tp-num">Book {words[n - 1]}</div>'
        f'<div class="tp-author">{escape(author)}</div></div>',
        f'<div class="front legal">{legal}</div>',
    ]
    for c in chs:
        text = G.path_for(n, c).read_text(encoding="utf-8")
        body = typeset.curl(text.split("\n", 1)[1].strip())
        if c["t"] in acts:
            k, name = acts[c["t"]]
            parts.append(f'<section class="part"><h1>Part {words[k - 1]}</h1>'
                         f'<p style="text-indent:0;text-align:center;margin-top:0.3in;font-style:italic">'
                         f'{escape(name)}</p></section>')
        parts.append(f'<section class="chapter">{chapter_html("## [" + c["t"] + "]" + chr(10) + chr(10) + body)}</section>')
    return (f'<!DOCTYPE html><html lang="en-GB"><head><meta charset="utf-8"><title>{escape(full)}</title>'
            f'<style>{css(title, author)}</style></head><body>{"".join(parts)}</body></html>')


NODE = r"""
const { chromium } = require('playwright');
(async () => {
  const [src, out] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + src, { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: out, preferCSSPageSize: true, printBackground: false,
                displayHeaderFooter: false, tagged: true, outline: false });
  await b.close();
})();
"""


def build(n, out):
    html = build_html(n)
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp, "book.html")
        src.write_text(html, encoding="utf-8")
        js = Path(tmp, "print.js")
        js.write_text(NODE, encoding="utf-8")
        subprocess.run(["node", str(js), str(src), str(Path(out).resolve())], check=True,
                       env={**__import__("os").environ, "NODE_PATH": subprocess.run(
                           ["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()})
    return out


if __name__ == "__main__":
    print(build(int(sys.argv[1]), sys.argv[2]))
