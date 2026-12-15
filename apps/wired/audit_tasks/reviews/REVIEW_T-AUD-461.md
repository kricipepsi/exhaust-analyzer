# REVIEW T-AUD-461 (wiki-only slice D17, local ruling; Cowork 2026-12-11)

**Verdict: ACCEPT, score 2, t=1/1.** Opus 5.5 medium headless. Data row: no second review.

## Facts re-derived
- `dslice.py check T-AUD-461 D17_wiki_only.csv`: `OK T-AUD-461: 25 facts, CONFIRMED=0 PARTLY=6 CONTRADICTED=0
  DESIGN_PARAMETER=4 OPEN=15, questions=6`, exit 0 (Cowork re-run). Commits 95e30f53, 3c0fd291: own files only.
- W0322-W0325 DESIGN_PARAMETER: the code's WVT thresholds and the tool's lambda-mismatch bands, each presented as
  the tool's on its wiki line. Accepted.
- W0290 (ambient O2 20.94 %) PARTLY on L0131 "about 20.9 %": precision differs; T-AUD-451 CONFIRMED the ~20.9 %
  fact on the same line. Consistent.
- W0336-W0339 direction-only PARTLY (false lean from an upstream leak; aged Rcal), no number; recorded in notes.
- W0333 OPEN: L0133 opposes the direction but gives no delta-lambda. Correct under R3.

## Applied
- `recheck/scratch/accept_dslice.sh 461 D17`: RULINGS.csv, prompt RESEARCH_T-AUD-461 (6 questions, 15 facts),
  facts build + check, answer row T-AUD-491.
