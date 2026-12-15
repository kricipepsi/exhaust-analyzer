# T-AUD-760 — authoring sidecar (Windows Cowork, 2026-12-13, batch 2)

Input: ledger row T-AUD-760 (triage T-AUD-685..688 of `repo/audit/FINDINGS_BASELINE_20261213.md`). Pre-authored for the
overnight loop (operator 2026-12-13: "pre-author additional 20 tasks for overnight loop", second batch). Tier 1;
runs on the agy lane, Neon medium. Docs row: no second review.

### Verified context ###
1. F-D1-19 on ffdc5aa1: vocabulary.py 18 rows, payload.py 9 rows; `vocabulary.py:3 ... labs/dtclab/docs/wiki/DTC_VOCABULARY.md exists=False`.

### Rulings and the tradeoff that lost ###
- Two schema files in one row (27 items). Lost: one row per file (two rows of 18 and 9 for the same kind of edit).
- Registers and facts are resynced by Cowork after acceptance. Lost: the row resyncs them itself (T-AUD-569 pattern);
  that serialises every row on FACTS.csv and blocks parallel runs.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | on base ffdc5aa1: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 2 | RAN | on base ffdc5aa1: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 3 | RAN | base `594 passed` on 5e307a5b (2026-12-13); ffdc5aa1 adds only task files |
| step 4 | DEFERRED | clean for this row's files |

### Exclusivity ###
Edits DTCLab vocabulary.py and payload.py comments and the DTCLab wiki. After T-AUD-694 (it edits dtclab/schemas/vocabulary.py); one at a time with T-AUD-708/759/761.

### Progress hook ###
T-AUD-760: vocabulary/payload citations named; docstring path fixed; F-D1-19 count -27.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)

- Correction 01 (2026-12-14): 6 citations named sections that do not state their codes; repoint or R2 rows; whole-file §NN -> subsection.
