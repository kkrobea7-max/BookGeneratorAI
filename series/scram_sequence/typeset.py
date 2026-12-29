"""Typographic quotes for the built books. The manuscript keeps straight quotes."""
import re

# Words that lose their front: 'em, '74, 'til. These take an apostrophe, not an opening quote.
ELIDED = re.compile(r"'(?=(?:em|til|cause|tis|twas|bout|cos|s|ll|d|\d\d)\b)", re.I)
OPENERS = " \t([\u201c\u2018"


def _curl(text, before):
    """Curl one run of prose. `before` is the last visible character already set."""
    text = ELIDED.sub("\u2019", text)
    out = []
    prev = before
    for ch in text:
        if ch in "\"'":
            opening = prev == "" or prev in OPENERS
            ch = ("\u201c" if opening else "\u201d") if ch == '"' else ("\u2018" if opening else "\u2019")
        out.append(ch)
        if ch != "*":  # emphasis marks are not visible characters
            prev = ch
    return "".join(out), prev


def curl(md):
    """Curl quotes line by line, leaving `code` and fenced displays alone."""
    out, fenced = [], False
    for line in md.split("\n"):
        if line.startswith("```"):
            fenced = not fenced
        elif not fenced:
            prev, parts = "", []
            for part in re.split(r"(`[^`]*`)", line):
                if part.startswith("`") and len(part) > 1:
                    prev = part[-2:-1] or prev
                else:
                    part, prev = _curl(part, prev)
                parts.append(part)
            line = "".join(parts)
        out.append(line)
    return "\n".join(out)


if __name__ == "__main__":
    assert curl('"It\'s *mine*," he said. *"No."*') == "\u201cIt\u2019s *mine*,\u201d he said. *\u201cNo.\u201d*"
    assert curl('"*Yes,*" she said, "in \'74." `A "B"`') == "\u201c*Yes,*\u201d she said, \u201cin \u201974.\u201d `A \"B\"`"
    print("ok")
