# REVIEW T-AUD-467 (wiki-only slice D23, local ruling; Cowork 2026-12-11)

**Verdict: ACCEPT, score 2, t=1/1.** Opus 5.5 medium headless. Data row: no second review.

## Facts re-derived
- `dslice.py check T-AUD-467 D23_wiki_only.csv`: `OK T-AUD-467: 25 facts, CONFIRMED=2 PARTLY=3 CONTRADICTED=0
  DESIGN_PARAMETER=0 OPEN=20, questions=8`, exit 0 (Cowork re-run). Commits 820387d1, 9130fbfe: own files only.
- W0867 CONFIRMED (about 2 % CO drop without air pump): L0148 states the same. W0870 CONFIRMED (8 -> 0.1 % CO with
  AIR): L0148 gives the same example. W0869 "up to 8 %" PARTLY (one shop test, no stated maximum). Accepted.
- W0856, W0864 PARTLY on L0526 (tier B) after-catalyst table values at lambda 1.00 / 0.96. Accepted.
- Direction-only evidence ruled OPEN here (unlike T-AUD-466's cause-list PARTLY rows): both readings are within R3;
  the stricter one costs nothing (the facts go to the prompt).

## Applied
- `recheck/scratch/accept_dslice.sh 467 D23`: RULINGS.csv, prompt RESEARCH_T-AUD-467 (8 questions, 20 facts),
  facts build + check, answer row T-AUD-499.
