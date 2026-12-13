# T-AUD-680 — authoring sidecar (Windows Cowork, 2026-12-13)

Operator 2026-12-13 (rows T-AUD-661..684 registered on request): accuracy baseline. Tier 2 (a bounded script over a
measured run), Plan NONE, Opus headless (Hydrogen out of quota; operator 2026-12-09 "use opus, agy is out").

### Verified context ###
1. `run_suite.py` on tip `40c553de`+ (no engine change since): exit 0 in 35 s, run `20261213_192642`;
   `accuracy {'total': 275, 'passed': 127}`, `failures_by_dimension.fault_family 55`, `total_run 314`, `crashes 0`.
2. Join on `cases_petrol_v7.csv` `expected_fault_family` over the 275 cases: 12 families; misfire 69/61, ecu_fault 31/16.
3. `apps/wired/v7/runs/` is git-ignored (`.gitignore:58`).

### Rulings and the tradeoff that lost ###
- Measure against the rebound expected values; no rebind. Lost: re-score against score_v3_yardstick (the frozen FL v3
  set), which counts a different population.
- The implementer writes the checker; Cowork pins P0-P4 from its own run so the checker cannot grade itself. Lost: a
  Cowork-written checker (costs more than the row).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | base: script absent (the pre-state fails) |
| step 2 | DEFERRED | red demo needs the report |
| step 3 | DEFERRED | only this row's files and the parallel slices |

### Exclusivity ###
Writes only `audit/accuracy_20261213/`, `audit/ACCURACY_BASELINE_20261213.md`, its note and RESULT. Disjoint from T-AUD-661..668.

### Progress hook ###
T-AUD-680: accuracy baseline, per-family table, confusion, failing cases; checker OK 275/127/12.

### Cold read ###
skipped, plan-gated (Plan: NONE, no trigger).

### Correction history ###
