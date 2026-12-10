# REVIEW T-AUD-452 (wiki-only slice D08, local ruling; Cowork 2026-12-11)

**Verdict: ACCEPT, score 2, t=1/1.** Opus 5.5 medium headless. Data row: no second review.

## Facts re-derived
- `dslice.py check T-AUD-452 D08_wiki_only.csv`: `OK T-AUD-452: 25 facts, CONFIRMED=0 PARTLY=2 CONTRADICTED=0
  DESIGN_PARAMETER=0 OPEN=23, questions=6`, exit 0 (Cowork re-run). Commits c0ce15e7, 786f4752: own files only.
- OW0291 PARTLY (10 deg BTDC base timing): L0056 (tier D) 0-12 deg BTDC; inside the range, tier D, so PARTLY.
- OW0305 PARTLY (30 kPa idle MAP): L0936 (untiered) 27 kPa at sea level; nearby value. Accepted.
- Example engine readings (OW0291-0293, OW0304, OW0305, OW0330) kept out of DESIGN_PARAMETER: the wiki presents
  them as engine readings (R3). Correct.

## Applied
- `recheck/scratch/accept_dslice.sh 452 D08`: RULINGS.csv, prompt RESEARCH_T-AUD-452 (6 questions, 23 facts),
  facts build + check, answer row T-AUD-481.
