# Review T-AUD-293 (inline, Cowork; tier 1, no task file) — ACCEPT 2026-12-09

Row: the ruling stage needs a tier for every document a FOUND claim cites. Measured 2026-12-09
(`recheck/scratch/found_tiers.py`): 275 FOUND claims in 37 prompts; best cited tier X 70, untiered cited paper 140,
C 49, D 14, none 2. The 140 rest on 40 distinct papers under `C:/4DApp/external_research/papers/pdf/`.

## Facts (app clone, branch audit-T-AUD-293, commit 440321ed)
- `tiers.py papers T-AUD-294 T-AUD-295`: `appended 40 papers to slices.csv, 2 slices of at most 20`; a re-run with
  a new ID appends 0; a known ID is refused (exit 2). Slice IDs now come from slices.csv (the fixed list is gone; the
  one-shot `slices` command is removed: its output is the first 107 rows, kept).
- Citation count = evidence lines over FOUND claims only (the D:/4DLab pass counted all claims).
- Simulated fills of 294 and 295 check OK (all 40 readable, sha8 match); slices 289-292 still check OK. ruff clean.

Score 1/5. Reviewer: Cowork (tool row; checked by the simulation above).
