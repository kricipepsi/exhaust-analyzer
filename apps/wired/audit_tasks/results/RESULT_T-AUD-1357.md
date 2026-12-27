# Result

## Status
completed

## Summary
OBDLab no longer computes or emits `o2_failure_mode`. The enum `O2FailureMode` and the wideband offset branch are gone, and `O2Normalizer.normalize` returns `(lambda, mode)`.
The `O2_CHANNEL_FAULT` mode, its voltage bounds and the clamped lambdas are unchanged. No diagnosis changed: 0 of 586 v7 records moved.
OBDLab goes from 594 to 576 tests, as the survey predicted.

## Files changed
- `b0e2d02e` deletion (20 files, +45 -424):
  - production, in `labs/obdlab/obdlab/`: `core/o2_normalizer.py`, `core/sensor_signal_translator.py`, `schemas/__init__.py`, `schemas/payload.py`, `schemas/vocabulary.py`;
  - tests: 15 files in `labs/obdlab/tests/`.
- `9a568c0c` register (7 files): `candidates_rest.csv`, `claims_rest.csv`, `crosscheck_obdlab.csv`, `labaudit/obdlab_docs_claims.csv`, `RULINGS.csv`, `FACTS.csv`, `FACT_MEMBERS.csv`.
- Last commit: this file and the progress note.

### Deleted tests (18 cases; paths from `labs/obdlab/tests/`)
- `unit/test_o2_normalizer.py` (10): `test_channel_fault_low_voltage_gives_stuck_lean`, `test_channel_fault_high_voltage_gives_stuck_rich`, `test_healthy_narrowband_gives_no_fault`,
  `test_wideband_offset_candidate_trigger`, `test_wideband_offset_in_band_gives_no_fault`, `test_wideband_offset_transient_cold_gives_no_fault`,
  `test_wideband_offset_transient_open_loop_gives_no_fault`, `test_wideband_offset_transient_wot_gives_no_fault`, `test_wideband_offset_transient_dfco_gives_no_fault`,
  `test_emitter_discipline_offset`.
- `test_t_aud_674_d4.py` (file, 3): `test_canonical_fuel_system_status_cl_gives_offset_candidate`, `test_legacy_fuel_sys_status_cl_still_gives_offset_candidate`,
  `test_canonical_fuel_system_status_ol_gives_no_fault`.
- `unit/test_payload.py` (2): `test_o2_failure_mode_defaults_to_no_fault`, `test_o2_failure_mode_stuck_lean_round_trip`.
- `unit/test_t_aud_689_gate_contract.py` (1): `test_r1_wideband_offset_uses_throttle_pos_pct`.
- `unit/test_sensor_signal_translator.py` (1): `test_wideband_offset_via_translator`.
- `unit/test_vocabulary.py` (1): the `O2FailureMode` case of the drift test.

### Re-pinned tests
- Return shape only, in `unit/test_o2_normalizer.py`: `test_narrowband_zone_midpoints`, `test_narrowband_zone_boundaries`, `test_narrowband_out_of_range_degrade`,
  `test_wideband_passthrough`, `test_wideband_boundaries_pass`, `test_dna_none_defaults_to_narrowband`, `test_wb_nb_sim_zone_midpoints`, `test_wb_nb_sim_zone_boundaries`,
  `test_wb_nb_sim_mode_is_not_narrowband`, `test_wb_nb_sim_out_of_range_degrade`; and `unit/test_t_aud_692_units.py::test_r1_wideband_out_of_range_raises`.
- `unit/test_t_aud_674_d3_nb_volt_bounds.py`: `test_in_pid_range_keeps_stuck_clamps` now pins the clamped lambda and the `O2_CHANNEL_FAULT` mode; `test_zone_reading_unchanged` pins lambda 1.00.
- `pid_logset/test_pid_logset_wiring_gate.py::test_pid_logset_case`: asserts the `O2_CHANNEL_FAULT` mode in place of the failure mode.
- `unit/test_payload.py::test_canonical_construction_round_trip`: loses the key.
- `unit/test_sensor_signal_translator.py`: `test_warm_idle_high_dna`, `test_null_dna_still_emits_payload` and `test_cold_engine_bucket_override` lose one assertion each.
- `regression/fixtures/case_01_stabilised_idle_healthy.json` and `case_07_omitted_bank_default.json`: lose one expected key, edited as text.
- `generative/test_boundary.py` and `generative/test_combinatorial.py`: lose the boxes `o2_stuck_lean` and `o2_stuck_rich`.
- Shared: `conftest.py` and `fixtures/descriptor.py` lose those two boxes; `is_default_shape` loses the failure-mode term. `_WIKI_EXEMPT` in `unit/test_vocabulary.py` loses two names.

## Commands executed
The First action, the Preconditions, all six Verification steps on `a76fc37f` and on `9a568c0c`; `resync_register.py --register rest-code --base a76fc37f --apply --drop-gone`;
`facts.py build`; `check_code_claims.py --group rest`; `v7_impact.py` on exported trees in `C:/4DApp/recheck/scratch/t1357/`; ruff, pyright, `isolation.py`.

## Validation evidence

| step | base `a76fc37f` | after `9a568c0c` |
|---|---|---|
| 1 obdlab | `594 passed` | `576 passed` |
| 2 wired | `401 passed` | `401 passed` |
| 3 ui | `214 passed` | `214 passed` |
| 4 v7 | `125/270 passed (46.30%)` | `125/270 passed (46.30%)` |
| 5 register sweep | `49 passed` | `49 passed` |
| 6 status | the progress note only | the progress note only, before its commit |

No suite summary line held `failed` or `error`.

## Criteria

| # | result | evidence |
|---|---|---|
| 1 | MET | 594 to 576 (-18), no `failed`; the 18 cases are named above |
| 2 | MET | wired 401 and ui 214, both equal to base, no `failed` |
| 3 | MET | `125/270` before and after; on exported trees 0 of 586 records differ in any field, and each run loaded its own tree's `obdlab` (23 payload fields, then 22) |
| 4 | MET | sweep `49 passed`; `CLAIMS OK group=rest candidates 362 covered claims 398` |
| 5 | MET | `git show --stat` of both commits lists only paths in Files to touch; the last commit holds the two reports |

## Decisions the task did not specify
1. I applied the survey's own row 5 diff (`trees/r4` to `trees/r5`). One hunk was not needed: `test_pid_logset_wiring_gate.py` already calls `is_default_shape`.
2. Beyond that diff, I removed text that the cut made false or dead, only in files of row 5: `o2_failure_mode` in the pipeline docstring of `sensor_signal_translator.py`, one comment
   in the wiring gate, and three section headings left with no test (two in `test_o2_normalizer.py`, one in `test_payload.py`).
3. I kept the four comments that cite wiki §6.7 with `STUCK_LEAN` or `STUCK_RICH` in `o2_normalizer.py`. They cite the wiki's name for the clamp, and the survey kept them.
4. **One amend.** My first code commit (`0eec69d8`) held only the deleted test file, because `git add` stopped on that already removed path. I checked that it was HEAD, mine and
   unpushed, then amended it to `b0e2d02e`, so that the deletion is one commit as Deliverable 1 asks. No other commit was rewritten.
5. The scripts and two exported trees are in `C:/4DApp/recheck/scratch/t1357/`. The folder can be deleted after review.

## Pre-existing changes preserved
The tree was clean at the start. The ledger commit `329e3524` (not mine) landed on the branch during this session and is untouched.

## Rollback
`git revert` of this row's commits, newest first. This row pushed nothing.

## Remaining risks or uncertainties
- **Old audit probes:** 14 files under `audit/` name the field, the enum or the normalizer; `audit/logic_20261213/probes/T-AUD-674/D4.py` is one of them.
  Expect some to break. They are outside the write scope and I did not run them.
- **Evidence script:** `apps/wired/fl_tasks/capture_upstream_evidence.py:149` still reads the field from the COMLab mirror. The task records that this was already dead.
- **Leftover text:** `labs/obdlab/tests/pid_logset/signal_map.md` lines 14, 15, 18 and 19 still name `o2_failure_mode`, and `tests/unit/test_t_aud_674_d2_fuel_status_absent.py:36` still
  passes it as an ignored key. `tests/scripts/project_obdlab_cases.py:37` and `tests/fixtures/obdlab_cases.csv` keep the empty column `expected_o2_failure_mode`.
  None is in the row 5 list, so I left them; T-AUD-1360 could take them.
- **Docs claims without a code link:** `OD0198` and `OD0552` still state the 0.05 offset, because the docs stay until T-AUD-1360 (R4).

## Branch and log
`329e3524` is not from this row.
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline a76fc37f..HEAD      (before the commit that holds this file)
9a568c0c chore(T-AUD-1357): rest-code register resync (31 moved, RK0022 and RK0023 dropped with their crosscheck rows, ruling and same_as); facts rebuilt, 2143
b0e2d02e refactor(T-AUD-1357): delete OBDLab's o2_failure_mode, O2FailureMode and the wideband offset branch (no reader)
329e3524 Ledger: T-AUD-1353 accepted (Opus APPROVE); T-AUD-1365 registered
```
