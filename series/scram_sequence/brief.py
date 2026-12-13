"""Drafting brief for one SCRAM Sequence chapter.

Prints everything a writer needs for one minute, straight from the
bible: the beat, the sensory anchor, where every cast member is, what
the POV characters know by now, who may be named yet, and the minutes
either side. Drafters work from this, never from memory.

Usage: python3 series/scram_sequence/brief.py 1 23:52
"""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent.parent))

import bible as B  # noqa: E402
import check as K  # noqa: E402
import gate as G  # noqa: E402


def brief(book, t):
    chs = B.ALL_BOOKS[book - 1]
    i = next(i for i, c in enumerate(chs) if c["t"] == t)
    ch = chs[i]
    m = K.minutes(t)
    out = [f"BOOK {book} '{B.BOOKS[book-1]['title']}', chapter {i+1} of {len(chs)}, header: # [{t}]",
           f"POV: {', '.join(B.CAST[p]['name'] for p in ch['pov'])}   turn: {ch['turn']}   words: {ch['words'] or G.DEFAULT_WORDS}",
           f"BEAT: {ch['beat']}", f"SENSE: {ch['sense']}", "", "WHERE EVERYONE IS (start of minute -> end of minute):"]
    for k in B.CAST:
        a, b = K.position(k, m), K.position(k, m + 1)
        if a or b:
            out.append(f"  {k:8} {a} -> {b}")
    out.append("")
    out.append("WHAT THE POV KNOWS BY NOW:")
    for p in ch["pov"]:
        known = [B.FACTS[f] for f, who, when in B.LEARNS if who == p and K.minutes(when) <= m]
        out.append(f"  {p}: " + ("; ".join(known) or "nothing from the fact list yet"))
    here = G.minute_key(book, t)
    banned = [n for key, (bk, tt) in B.FIRST_MENTION.items() if here < G.minute_key(bk, tt)
              for n in G.SURFACE.get(key, [])]
    out.append("")
    out.append("DO NOT NAME YET: " + ", ".join(banned))
    sig = [s for s in B.SIGNATURE_LINES if s in ch["beat"]]
    if sig:
        out.append("SIGNATURE LINE TO LAND, verbatim, once: " + " | ".join(sig))
    out.append("")
    if i:
        out.append(f"PREVIOUS [{chs[i-1]['t']}]: {chs[i-1]['beat']}")
    if i + 1 < len(chs):
        out.append(f"NEXT [{chs[i+1]['t']}]: {chs[i+1]['beat']}")
    return "\n".join(out)


if __name__ == "__main__":
    print(brief(int(sys.argv[1]), sys.argv[2]))
