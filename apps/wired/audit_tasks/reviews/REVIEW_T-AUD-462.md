# REVIEW T-AUD-462 (wiki-only slice D18, local ruling; Cowork 2026-12-11)

**Verdict: ACCEPT, score 2, t=1/1.** Opus 5.5 medium headless. Data row: no second review.

## Facts re-derived
- `dslice.py check T-AUD-462 D18_wiki_only.csv`: `OK T-AUD-462: 25 facts, CONFIRMED=0 PARTLY=11 CONTRADICTED=0
  DESIGN_PARAMETER=0 OPEN=14, questions=6`, exit 0 (Cowork re-run). Commits e7918c8b, 50e8bcb3: own files only.
- W0345 (+-0.08 "is normal") kept OPEN, not DESIGN_PARAMETER: the wiki presents it as true of analysers. Correct.
- Direction-only PARTLY rows (W0409, W0414, W0415, W0424, W0425, W0431) carry "no figure stated" fix_values;
  direction conflicts (W0412 lean HC, W0420 misfire NOx) went to OPEN with the conflict in why_suspect. Accepted.
- W0407 (lambda 0.97-1.03) PARTLY: L0206 states no rpm; W0413/W0427 rest on MOTOR's engine-out curve (L0148).
- Stray helper `C:/4DApp/recheck/t462/s.sh` (git-ignored) removed by Cowork.

## Applied
- `recheck/scratch/accept_dslice.sh 462 D18`: RULINGS.csv, prompt RESEARCH_T-AUD-462 (6 questions, 14 facts),
  facts build + check, answer row T-AUD-492.
