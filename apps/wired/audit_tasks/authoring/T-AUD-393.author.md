# T-AUD-393 — authoring sidecar (Windows Cowork, 2026-12-10)

Input: survey `repo/apps/wired/audit_tasks/surveys/T-AUD-347_maf_displacement.md` (Q2 path, Q5 design, Q6 tests),
handoff 20261210_1323 item 3. Split strictly: this row builds the signal (one deliverable: displacement reaches the
engine and `maf_per_litre` resolves; pass line: NEW tests pass, corpus `compared 314` with no moved case). T-AUD-394
moves LC-003/SF-004 onto it (rule values, corpus delta, register). Tier 2, Opus 5.5 medium headless (agy out,
operator 2026-12-09).

### Verified context ###
1. Baselines on `audit-T-AUD-358` `84538e05` (2026-12-10): comlab `registry tests` `1015 passed, 5 skipped`;
   `apps/wired` `200 passed`; `apps/ui` `138 passed`.
2. P4: `composition.py:753` `"engine_displacement_liters": 2.0,` and `:764` `"confidence": "NONE",` inside
   `_build_fallback_vin_dna` (sed -n 743,765p).
3. Every reader of `obs.obd_pids` gets its pid by name (`integration_shim.py:614`, `:674-736`): a new pid moves no
   score. `_build_observation` resolves every `_PID_DISPATCH` key, so the derived entry needs no change there.
4. `apps/wired/tests/test_t_coma_14_no_dead_pid.py` checks only the sources in its `_SOURCES` map; a `derived` source is
   outside it (read lines 15-31).
5. A second `SessionMetadata(` builder: `labs/comlab/comlab/schemas/ingestion.py:548` (the `vehicle_dna` path). R1 covers it.
6. `run_suite.py` prints no per-case CHANGED line; the step 4 comparison of runs `20261210_131453` and
   `20261210_135441` printed only `compared 314`.

### Rulings and the tradeoff that lost ###
- Fallback detection by `confidence == "NONE"` in `_build_metadata`. Lost: setting the fallback dict's displacement
  to `None`; it would also change the OBDLab view (`or 0.0` -> None for a 2.0 it gets today) and move the corpus.
- A `derived` dispatch source computed in `_resolve_single_source`. Lost: overwriting `obd_pids` in
  `_build_observation` plus an exemption in `_audit_pid_coverage` (two edits, and a second place that decides pids).
- No rule change here. Lost: the survey's single build row (rules + plumbing + register in one row; strict split).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1, step 2 | RAN (base) | `1015 passed, 5 skipped`; `200 passed` (Verified context 1); after the edit DEFERRED: P1/P2 plus the NEW tests |
| step 3 | RAN (base) | the counts block: fault_family 91, fault_code 156, state 8, confidence 111, perception_gap 75, demotion_note_contains 5 (`recheck/scratch/t393_base_suite.txt`) |
| step 4 | RAN | `compared 314` on two runs of the base (Verified context 6) |
| step 5 | DEFERRED | empty |

### Exclusivity ###
Touches `integration_shim.py`, `composition.py`, `ingestion.py`, `lab_pipeline_aggregator.py`: no other row runs on
these files in parallel. T-AUD-394 waits on this row.

### Progress hook ###
T-AUD-393: displacement reaches the engine; derived pid maf_per_litre; corpus must not move.

### Cold read ###
cold read 2026-12-10: skipped, plan-gated (Plan: NONE; no contradiction grep hit).
