# Review T-AUD-285 (inline, Cowork; tier 1, no task file) — ACCEPT 2026-12-09

Row: the gap REVIEW_T-AUD-267 left ("the 10 claims whose root is a wiki claim outside every slice").

## Facts (measured 2026-12-09 on `audit-T-AUD-285`, cut from `audit-T-AUD-284`)
- Roots found by following `same_as` through the code registers and `claims.csv`; a root counts as covered when it is in
  `verdicts.csv`, `slices.csv` or named in any `RESEARCH_*.md` (helper `C:/4DApp/recheck/scratch/unsliced.py`).
  Domain code claims with an uncovered wiki root: 10 claims, 5 roots (W0064, W0066, W0085, W0090, W0334).
- W0090 (Hcv 1.85) stays out: held for the Bell 2006 thesis (PAPER_WIKI_CHECK_20261208.md, operator act).
- `slices.csv` +4 rows (T-AUD-285: W0064, W0066, W0085, W0334). `build_prompt.py check T-AUD-285`: OK, 4 claims,
  4 questions. No question states an expected value.
- W0085 (HC_FACTOR 0.0025 per ppm) already carries a suspect (Brettschneider K1 = 6 gives 0.0006 per ppm) and the
  deferred design row T-GASA-F14; the prompt asks for the primary source.

Score 1/5. Reviewer: Cowork (docs row; no second model).
