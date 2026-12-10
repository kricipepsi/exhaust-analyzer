# REVIEW T-AUD-464 (wiki-only slice D20, local ruling; Cowork 2026-12-11)

**Verdict: ACCEPT, score 2, t=1/1.** Opus 5.5 medium headless. Data row: no second review.

## Facts re-derived
- `dslice.py check T-AUD-464 D20_wiki_only.csv`: `OK T-AUD-464: 25 facts, CONFIRMED=0 PARTLY=0 CONTRADICTED=0
  DESIGN_PARAMETER=0 OPEN=25, questions=7`, exit 0 (Cowork re-run). Commits 6b267f07, 585aa4a5: own files only.
- All OPEN: Cowork re-ran `oil.{0,40}(burn|consum).{0,80}HC` -> only L0836, a hydrogen-engine paper with no
  petrol oil-burning value. OPEN is right. W0601 (HC > 2000 ppm oil burning) OPEN: the 2000 ppm hits are misfire.
- Field-case values W0607-W0619 kept out of DESIGN_PARAMETER (presented as engine readings). Correct.

## Applied
- `recheck/scratch/accept_dslice.sh 464 D20`: prompt RESEARCH_T-AUD-464 (7 questions, 25 facts), facts build +
  check, answer row T-AUD-495.
