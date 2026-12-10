# REVIEW T-AUD-459 (wiki-only slice D15, local ruling; Cowork 2026-12-11)

**Verdict: ACCEPT, score 2, t=1/1.** Opus 5.5 medium headless. Data row: no second review.

## Facts re-derived
- `dslice.py check T-AUD-459 D15_wiki_only.csv`: `OK T-AUD-459: 25 facts, CONFIRMED=1 PARTLY=7 CONTRADICTED=0
  DESIGN_PARAMETER=2 OPEN=15, questions=6`, exit 0 (Cowork re-run). Commits 3b589cbd, 9bbab3ec: own files only.
- W0171 CONFIRMED (1 % partially burned fuel ~ 200 ppm HC): L0126 states the same relation. Accepted.
- W0117 (60 s stabilised idle gate) and W0137 (sum-valid floor) DESIGN_PARAMETER: tool gates on their wiki lines.
- PARTLY rows: W0091 (H/C 4 for CNG, not pure methane), W0101/W0102/W0107 (direction only, no magnitude),
  W0142/W0143 (pre-cat, no rpm), W0179 (no-cat bound). Each weaker than the wiki, as PARTLY says.

## Applied
- `recheck/scratch/accept_dslice.sh 459 D15`: RULINGS.csv, prompt RESEARCH_T-AUD-459 (6 questions, 15 facts),
  facts build + check, answer row T-AUD-489.
