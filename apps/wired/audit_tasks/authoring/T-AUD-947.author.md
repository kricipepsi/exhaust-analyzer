# T-AUD-947 — authoring sidecar (Windows Cowork, 2026-12-15, day, session 5)

Input: ledger row T-AUD-947, slice S10 of `testcsv_v7/SPEC.md` (e). Tier 2, headless Opus 5.5 medium (agy out). Plan
NONE. Generated with the other 17 slice files from one template (`recheck/scratch/gen_slice_tasks.py`).

### Verified context ###
1. P1: SPEC.md (e) lists 27 ids for S10 (parsed by the generator at authoring).
2. `check_case.py` accepted in T-AUD-937 (31 tests; 274 v6 lines).
3. `check_slice.py` (Cowork inline, T-AUD-937 follow-up) prints the step 2 line; self-test at authoring.

### Rulings and the tradeoff that lost ###
- One template for all 18 slices. Lost: hand-written files (drift between slices).
- The auditor finds the v6 source document by grep (SPEC (f) maps candidates only). Lost: a separate source-mapping
  row (one more serial row before any slice).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | check_case output on the slice ids at authoring |
| step 2 | RAN | check_slice.py 10 at authoring |
| step 3 | DEFERRED | needs S10.csv |
| step 4 | DEFERRED | see Verification |

### Exclusivity ###
`testcsv_v7/slices/S10.*` only; slice rows may run in parallel.

### Progress hook ###
T-AUD-947: S10 viability verdicts for 27 cases and their v7 CSV rows.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
