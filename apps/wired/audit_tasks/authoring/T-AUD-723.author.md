# T-AUD-723 — authoring sidecar (Windows Cowork, 2026-12-13, batch 2)

Input: ledger row T-AUD-723 (triage T-AUD-685..688 of `repo/audit/FINDINGS_BASELINE_20261213.md`). Pre-authored for the
overnight loop (operator 2026-12-13: "pre-author additional 20 tasks for overnight loop", second batch). Tier 2;
runs on the agy lane, Neon medium. Code row: second review by Codex gpt-6.2-sol medium.

### Verified context ###
1. Probe F-D2-26 on ffdc5aa1: `scenarios=40 orphans=9`, titles listed in the probe output.

### Rulings and the tradeoff that lost ###
- Test the existing behaviour. Lost: delete the scenarios; they describe live GASLab rules.
- Registers and facts are resynced by Cowork after acceptance. Lost: the row resyncs them itself (T-AUD-569 pattern);
  that serialises every row on FACTS.csv and blocks parallel runs.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | on base ffdc5aa1: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 2 | RAN | base `314 passed, 1 skipped, 4 deselected` on 5e307a5b (2026-12-13); ffdc5aa1 adds only task files |
| step 3 | DEFERRED | clean for this row's files |

### Exclusivity ###
Creates one GASLab test, may edit BDD_GASLab.md:30-34. After T-AUD-721 (labs/gaslab/docs/). Parallel with T-AUD-722 (disjoint files).

### Progress hook ###
T-AUD-723: GASLab BDD orphans 0; :30-34 ruled.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)
