# T-AUD-751 — authoring sidecar (Windows Cowork, 2026-12-13, batch 2)

Input: ledger row T-AUD-751 (triage T-AUD-685..688 of `repo/audit/FINDINGS_BASELINE_20261213.md`). Pre-authored for the
overnight loop (operator 2026-12-13: "pre-author additional 20 tasks for overnight loop", second batch). Tier 1;
runs on the agy lane, Neon medium. Docs row: no second review.

### Verified context ###
1. Probe F-D1-18 on ffdc5aa1: decoder.py 3 (171, 847, 864), cylinder_heuristic.py 8 (53, 55, 57, 204 x2, 254 x2, 302), stress_rpm.py 5 (11, 12, 14, 30, 32).

### Rulings and the tradeoff that lost ###
- Cite the measured derivation as a design parameter. Lost: a research prompt for each heuristic; the values are product heuristics, not domain facts.
- Registers and facts are resynced by Cowork after acceptance. Lost: the row resyncs them itself (T-AUD-569 pattern);
  that serialises every row on FACTS.csv and blocks parallel runs.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | on base ffdc5aa1: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 2 | RAN | on base ffdc5aa1: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 3 | RAN | base `441 passed, 8 skipped` on 5e307a5b (2026-12-13); ffdc5aa1 adds only task files |
| step 4 | DEFERRED | clean for this row's files |

### Exclusivity ###
Edits VINLab decoder.py, cylinder_heuristic.py and stress_rpm.py comments and the VINLab wiki. After T-AUD-702 (decoder.py).

### Progress hook ###
T-AUD-751: VINLab uncited literals 0.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)
