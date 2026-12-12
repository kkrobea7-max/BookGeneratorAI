# Critic benchmark

The anti-slop critic decides which chapters get rewritten and which books ship. This benchmark checks it against text whose origin is known, so its verdicts can be trusted or fixed.

A good critic passes chapters that published novelists wrote and fails chapters that language models wrote. The benchmark measures both rates.

## Data

| Set | What it is | Chapters (3,000 words) |
|---|---|---|
| Modern human | 23 novels from 1903 to 1929: Hemingway, Fitzgerald, Woolf, Faulkner, Christie, Lewis, Wharton, Wodehouse, Buchan, London, Lovecraft, Burroughs | 486 |
| Classic human | The NLTK Gutenberg sample: Austen, Chesterton, Melville, Carroll, Edgeworth, Bryant, Burgess | 333 |
| Machine | EQ-Bench Creative Writing v3 stories from 105 models, from Llama 3.2 1B to GPT-5.5 and Claude Opus 4.8 | 3,911 |

Authors and models are split into train and test by a hash of their name. Everything was fitted on train. Test holds 5 modern authors, 2 classic authors and 46 models that the fitting never saw.

The modern set is the newest human fiction that is free to redistribute. It is still a century old, so features that only date a text (semicolons, exclamation marks, dashes) were left out of the style meter.

## Results on held-out authors and models

Share of chapters failed.

| Critic | Modern human | Classic human | Machine |
|---|---|---|---|
| Old `audit_slop` | 67.1% | 84.1% | 80.4% |
| Style meter alone | 0.5% | 0.0% | 97.9% |
| New `audit_slop` (meter plus the recalibrated rules) | 7.4% | 9.8% | 98.4% |

At 1,500-word chapters the meter alone fails 2.7% of modern human chapters and catches 94.2% of machine ones.

The old critic failed more Hemingway, Woolf and Lewis chapters than model chapters. Its rhythm rules barely separated the two, and its filter-word rules fired more often on published fiction:

| Old rule | Modern human | Machine |
|---|---|---|
| 5+ mid-length sentences in a row | 42.0% | 60.9% |
| 4 sentences with the same opening word | 27.0% | 41.1% |
| "seemed to be" | 23.3% | 7.7% |
| "he felt that" | 8.0% | 0.2% |

The phrase list (`FORBIDDEN_SLOP_PATTERNS`) is precise but rare: "a testament to" appears in 8.5% of machine chapters and no human ones. It is unchanged.

## What still misses

- The new critic misses its own 5% target for human chapters on test (7.4%). The rest comes from rules kept on purpose and set on train only: the repeated-opener rule (now 6 in a row) fails 3.7% of held-out human chapters and only 6.9% of machine ones. Its threshold was not tuned on test.
- The newest models are the hardest to catch. On test, Claude Fable 5 is caught in 86% of chapters, and Claude Opus 4.8 and GPT-4 in 90%.
- The machine stories answer short prompts, not book outlines. A book from this pipeline, with its voice guide and revision passes, may read differently.

## The style meter

`agents/style_meter.py` measures 13 rates per chapter: slop-lexicon density, colons, "not X, but Y", similes, "something", "the way", "said", sentence and paragraph length, one-sentence paragraphs, dialogue share, sentence-length spread and questions. A logistic model in `agents/data/style_model.json` combines them. The threshold fails at most 5% of modern human training chapters.

When a chapter fails, each feature that pushed it is reported with its value, the published range and a concrete fix. The revision loop sends those notes only to the scenes that measure as machine-like.

The lexicon is the antislop-sampler list by Sam Paech (Apache-2.0), in `agents/data/slop_lexicon.json`.

## Run it

```bash
python3 bench/corpus.py --fetch       # once: about 250 MB into bench/.data
python3 bench/critic_bench.py         # old critic and meter, with per-rule rates
python3 bench/train_style_meter.py    # refit style_model.json on train
BENCH_CHUNK_WORDS=1500 python3 bench/critic_bench.py meter
```

Stdlib only. The same data gives the same numbers on every run.
