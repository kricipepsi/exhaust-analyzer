# REVIEW T-AUD-471 (wiki-only slice D27, local ruling; Cowork 2026-12-11)

**Verdict: ACCEPT, score 2, t=1/1.** Opus 5.5 medium headless. Data row: no second review.

## Facts re-derived
- `dslice.py check T-AUD-471 D27_wiki_only.csv`: `OK T-AUD-471: 25 facts, CONFIRMED=0 PARTLY=16 CONTRADICTED=0
  DESIGN_PARAMETER=0 OPEN=9, questions=3`, exit 0 (Cowork re-run). Commits 3708e3bf, 547d0a1c: own files only.
- All 16 PARTLY rest on L0158 (tier D training chart), direction only ("Some Increase", "Large Decrease"); each
  fix_value says no value stated. The wiki's numeric bands stay unsourced. Accepted as PARTLY (R3, tier D).
- Finding (soft, no data effect): 11 quotes span 2-6 short chart lines, not one line as R5 says; `check` matches on
  collapsed whitespace and the note gives each line range, so a reader finds them. Accepted as recorded.
- Lambda facts left OPEN rather than inferred from CO/O2 directions. Correct (R3: no own derivation).

## Applied
- `recheck/scratch/accept_dslice.sh 471 D27`: RULINGS.csv, prompt RESEARCH_T-AUD-471 (3 questions, 9 facts),
  facts build + check, answer row T-AUD-504.
