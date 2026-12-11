# REVIEW T-AUD-472 (wiki-only slice D28, local ruling; Cowork 2026-12-11)

**Verdict: ACCEPT, score 2, t=1/1.** Opus 5.5 medium headless. Data row: no second review.

## Facts re-derived
- `dslice.py check T-AUD-472 D28_wiki_only.csv`: `OK T-AUD-472: 25 facts, CONFIRMED=0 PARTLY=7 CONTRADICTED=0
  DESIGN_PARAMETER=0 OPEN=18, questions=5`, exit 0 (Cowork re-run).
- Commit f2da37a9 also carries `results/RESULT_T-AUD-473.md` (+10/-1): the T-AUD-473 implementer had staged it in the
  shared index when T-AUD-472 committed (implementer reported it). Same branch, content is T-AUD-473's own; no data
  loss. Process finding: parallel implementers share one git index, so `git add` + `git commit` can sweep a sibling's
  staged file; `git commit -- <paths>` commits only the named paths. Recorded in MEMORY.md.
- PARTLY rows: L0720 (one high-mileage car, NON-PETROL tag, suspected valve seals) and L0157/L0122 cause lists.
  Each weaker than the wiki, as PARTLY says.

## Applied
- `recheck/scratch/accept_dslice.sh 472 D28`: RULINGS.csv, prompt RESEARCH_T-AUD-472 (5 questions, 18 facts),
  facts build + check, answer row T-AUD-507.
