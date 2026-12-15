# T-AUD-959 — authoring sidecar (Windows Cowork, 2026-12-15, day, session 5)

Input: ledger row T-AUD-959, slice S03 of `testcsv_v7/SPEC.md` (e). Tier 2, headless Opus 5.5 medium (agy out). Plan
NONE. Generated with the other 17 slice files from one template (`recheck/scratch/gen_slice_tasks.py`).

### Verified context ###
1. P1: SPEC.md (e) lists 28 ids for S03 (parsed by the generator at authoring).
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
| step 2 | RAN | check_slice.py 03 at authoring |
| step 3 | DEFERRED | needs S03.csv |
| step 4 | DEFERRED | see Verification |

### Exclusivity ###
`testcsv_v7/slices/S03.*` only; slice rows may run in parallel.

### Progress hook ###
T-AUD-959: S03 viability verdicts for 28 cases and their v7 CSV rows.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
- 2026-12-15 (B87, from T-AUD-954): Verification step 3 expected-text for a header-only CSV changed from "no output" to "`0`, then `exit 0`" (`test -s` is true on a header-only file).
