# T-AUD-708 — authoring sidecar (Windows Cowork, 2026-12-13, batch 2)

Input: ledger row T-AUD-708 (triage T-AUD-685..688 of `repo/audit/FINDINGS_BASELINE_20261213.md`). Pre-authored for the
overnight loop (operator 2026-12-13: "pre-author additional 20 tasks for overnight loop", second batch). Tier 1;
runs on the agy lane, Neon medium. Docs row: no second review.

### Verified context ###
1. Probe F-D1-9 on ffdc5aa1: `ranking.py:75,76,77,166 14.2 RESOLVED+VALUE_ABSENT`, `REPRODUCES: 4`.
2. Probe F-D1-17: `dtclab/dtclab/family_map.py: 8, dtclab/dtclab/ranking.py: 4` of 14.
3. F-D1-19 rows per file (scratch lister over the probe): family_map.py 17, freeze_frame.py 25, vocabulary.py 18, freeze_frame_extractor.py 14, payload.py 9, dtc_ingestion_gate.py 1, OBDLab vocabulary.py 4 (total 88).

### Rulings and the tradeoff that lost ###
- Named citations plus a design-parameter table. Lost: delete the citations; that hides which numbers are design choices.
- Split by file into four rows (strict split, about 30 items each). Lost: one 100-item row.
- Registers and facts are resynced by Cowork after acceptance. Lost: the row resyncs them itself (T-AUD-569 pattern);
  that serialises every row on FACTS.csv and blocks parallel runs.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | on base ffdc5aa1: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 2 | RAN | on base ffdc5aa1: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 3 | RAN | on base ffdc5aa1: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 4 | RAN | on base ffdc5aa1: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 5 | RAN | base `594 passed` on 5e307a5b (2026-12-13); ffdc5aa1 adds only task files |
| step 6 | DEFERRED | clean for this row's files |

### Exclusivity ###
Edits DTCLab ranking.py and family_map.py comments and the DTCLab wiki. Runs after T-AUD-694 (which edits `labs/dtclab/dtclab/`); T-AUD-759/760/761 also edit the DTCLab wiki, so they run one at a time with this row.

### Progress hook ###
T-AUD-708: ranking/family_map citations named and value-bearing; F-D1-9 and DTCLab F-D1-17 flip.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)
