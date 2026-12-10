# T-AUD-359 — authoring sidecar (Windows Cowork, 2026-12-10, overnight)

Input: the T-AUD-349 review (P0040 ethanol blends, P0216 LPG fleet in a corpus called petrol-screened). Tier 2, Opus 5.5
medium headless.

### Verified context ###
1. `C:/4DApp/recheck/scratch/papers/papers_paths.txt`: 229 lines (P#### TAB path); `md/` holds 229 converted papers.
2. `sources.csv`: 9 rows with url `paper:P####` (S090-S098, T-AUD-349).
3. Petrol-only scope: operator 2026-12-08 (memory `petrol-only-scope`).

### Rulings and the tradeoff that lost ###
- Classify per paper with the deciding line; re-check only the merged verdicts on mixed papers. Lost: dropping every
  mixed paper (P0218 compares fuels but its quoted row is spark-ignition petrol, T-AUD-349).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1, step 2, step 3 | DEFERRED | class counts; header; empty status |

### Exclusivity ###
Creates one CSV; touches no register.

### Progress hook ###
T-AUD-359: fuel class per converted paper; merged paper verdicts re-checked.

### Cold read ###
cold read 2026-12-10: skipped, plan-gated (Plan: NONE; no contradiction grep hit).
