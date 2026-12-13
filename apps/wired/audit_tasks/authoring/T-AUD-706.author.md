# T-AUD-706 — authoring sidecar (Windows Cowork, 2026-12-13)

Input: ledger row T-AUD-706 (triage T-AUD-685..688 of `repo/audit/FINDINGS_BASELINE_20261213.md`). Pre-authored for the
overnight loop (operator 2026-12-13: "prepare tasks for overnight loop - pre-author 20 tasks"). Tier 2; runs on Opus
5.5 medium headless (Hydrogen lane out of quota). Code rows get a second review (Codex or lane).

### Verified context ###
1. Probes F-D1-7/8/15/16/17 reproduce on 5e307a5b (FINDINGS_BASELINE).
2. F-D1-16: TFT 15 % stated at OBDLab_KG_Wiki.md §10.3 (line 451).

### Rulings and the tradeoff that lost ###
- Mark uncited values as design parameters. Lost: find a source for each; that is T-AUD-682's source-strength triage.
- Registers and facts are resynced by Cowork after acceptance. Lost: the row resyncs them itself (T-AUD-569 pattern);
  that serialises every row on FACTS.csv and blocks parallel runs.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | on base 5e307a5b: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 2 | RAN | on base 5e307a5b: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 3 | RAN | on base 5e307a5b: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 4 | RAN | on base 5e307a5b: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 5 | RAN | on base 5e307a5b: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 6 | RAN | base `568 passed` on 5e307a5b (2026-12-13) |
| step 7 | DEFERRED | clean for this row's files |

### Exclusivity ###
Comment edits in six OBDLab files. Runs after T-AUD-689, 690 and 692 (same files).

### Progress hook ###
T-AUD-706: OBDLab citations repointed or marked design parameter; 5 probes; comment-only diff.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)
