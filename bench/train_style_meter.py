"""Fits agents/data/style_model.json on the train split only.

Logistic regression by iteratively reweighted least squares, classes
weighted equally, stdlib only so the result is reproducible without
numpy. The flagging threshold is set so that at most 5% of the human
training chapters fail; the test split is never touched here.

    python3 bench/train_style_meter.py
"""

import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "bench"))

from corpus import load  # noqa: E402
from agents.style_meter import FEATURES, measure  # noqa: E402

L2 = 1.0
HUMAN_FAIL_BUDGET = 0.05


def _solve(a, b):
    """Gaussian elimination with partial pivoting."""
    n = len(b)
    m = [row[:] + [b[i]] for i, row in enumerate(a)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(m[r][c]))
        m[c], m[p] = m[p], m[c]
        for r in range(n):
            if r != c and m[r][c]:
                f = m[r][c] / m[c][c]
                m[r] = [x - f * y for x, y in zip(m[r], m[c])]
    return [m[i][n] / m[i][i] for i in range(n)]


def fit(rows, labels, weights):
    k = len(rows[0])
    beta = [0.0] * (k + 1)
    xs = [[1.0] + r for r in rows]
    for _ in range(25):
        h = [[0.0] * (k + 1) for _ in range(k + 1)]
        g = [0.0] * (k + 1)
        for x, y, w in zip(xs, labels, weights):
            p = 1 / (1 + math.exp(-sum(b * v for b, v in zip(beta, x))))
            s = w * p * (1 - p)
            for i in range(k + 1):
                g[i] += w * (y - p) * x[i]
                for j in range(k + 1):
                    h[i][j] += s * x[i] * x[j]
        for i in range(1, k + 1):
            h[i][i] += L2
            g[i] -= L2 * beta[i]
        step = _solve(h, g)
        beta = [b + d for b, d in zip(beta, step)]
        if max(abs(d) for d in step) < 1e-8:
            break
    return beta


def quantile(values, q):
    values = sorted(values)
    return values[min(len(values) - 1, int(q * len(values)))]


def main():
    train = [s for s in load() if s["split"] == "train"]
    names = list(FEATURES)
    raw = [measure(s["text"]) for s in train]
    logged = [[math.log1p(r[n]) for n in names] for r in raw]
    mean = [sum(col) / len(col) for col in zip(*logged)]
    scale = [math.sqrt(sum((v - m) ** 2 for v in col) / len(col)) or 1.0 for col, m in zip(zip(*logged), mean)]
    z = [[(v - m) / s for v, m, s in zip(row, mean, scale)] for row in logged]
    labels = [s["label"] for s in train]
    n_machine = sum(labels)
    n_human = len(labels) - n_machine
    weights = [0.5 * len(labels) / (n_machine if y else n_human) for y in labels]
    beta = fit(z, labels, weights)

    logits = [beta[0] + sum(b * v for b, v in zip(beta[1:], row)) for row in z]
    # Calibrate on the modern human novels: a commercial book should read like them
    human_logits = [l for l, s in zip(logits, train) if s["set"] == "modern"]
    threshold = quantile(human_logits, 1 - HUMAN_FAIL_BUDGET)

    modern = [r for r, s in zip(raw, train) if s["set"] == "modern"]
    model = {
        "about": "Fitted by bench/train_style_meter.py on the train split of bench/corpus.py. Do not edit by hand.",
        "features": names,
        "mean": dict(zip(names, (round(v, 6) for v in mean))),
        "scale": dict(zip(names, (round(v, 6) for v in scale))),
        "weights": dict(zip(names, (round(v, 6) for v in beta[1:]))),
        "bias": round(beta[0], 6),
        "threshold": round(threshold, 6),
        "human_range": {
            n: [round(quantile([r[n] for r in modern], q), 3) for q in (0.05, 0.5, 0.95)] for n in names
        },
        "train_counts": {"human": n_human, "machine": n_machine},
    }
    out = ROOT / "agents" / "data" / "style_model.json"
    out.write_text(json.dumps(model, indent=2) + "\n")
    print(json.dumps(model["weights"], indent=2))
    print(f"threshold {threshold:.3f} -> {out}")


if __name__ == "__main__":
    main()
