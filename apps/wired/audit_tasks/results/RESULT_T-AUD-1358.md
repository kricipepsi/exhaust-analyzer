# Result

## Status
completed

## Summary
OBDLab's payload no longer carries `calculated_engine_load_pct`, `manifold_vacuum_kpa`, `intake_air_temp_c`, `throttle_pos_pct`, `per_cylinder_misfire_counts` and `ltft_cell_vector`.
The six inputs and their validation are unchanged. The v7 case checker now reads the MAP range (0.0 to 255.0, as before) from `physical_sensor_bounds.json`.
No diagnosis changed: 0 of 586 v7 records moved. OBDLab goes from 576 to 565 tests, as the survey predicted.

One soft finding on the task file (`progress_notes/T-AUD-1358.blocker.json`): its body stands twice, and the second Out of scope section excludes slice 6, this row's own work. I followed the first copy.

Time: implement and verify, 2026-12-27T08:16:01Z to 2026-12-27T08:25:28Z, 9.4 min, context ABSENT (not shown).

## Files changed
- `2bdda37f` deletion (11 files, +30 -135):
  - production, in `labs/obdlab/obdlab/`: `core/sensor_signal_translator.py`, `schemas/payload.py`;
  - checker: `apps/wired/audit_tasks/testcsv_v7/check_case.py`;
  - tests: 8 files in `labs/obdlab/tests/`.
- `17f6694c` register (5 files): `candidates_rest.csv`, `claims_rest.csv`, `crosscheck_obdlab.csv`, `FACTS.csv`, `FACT_MEMBERS.csv`. `RULINGS.csv` and `labaudit/` needed no change.
- Last commit: this file, the progress note and the blocker record.

### Deleted tests (11 cases; paths from `labs/obdlab/tests/`)
- `unit/test_payload.py` (8): `test_calculated_engine_load_pct_at_boundary`, `test_calculated_engine_load_negative_rejected`, `test_calculated_engine_load_above_100_rejected`,
  `test_manifold_vacuum_null_accepted`, `test_manifold_vacuum_negative_rejected`, `test_iat_and_tps_at_boundaries`, `test_iat_out_of_bounds_rejected`, `test_tps_out_of_bounds_rejected`.
- `unit/test_t_aud_836_absent_pids_none.py::test_absent_pid_gives_none` (3): the load, IAT and TPS parameter cases.

### Re-pinned tests
- `unit/test_payload.py::test_canonical_construction_round_trip`: loses the six keys; the shared `_canonical_kwargs` loses five (it never had `ltft_cell_vector`).
- `unit/test_sensor_signal_translator.py`: `test_warm_idle_high_dna`, `test_iat_tps_inputs_and_ground_trace`, `test_per_cylinder_misfire_counts_inputs` and `test_ltft_cell_vector_inputs` lose their
  assertions on the six outputs. Every rejection assertion stays.
- `unit/test_t_aud_836_absent_pids_none.py`: `test_all_four_absent_give_none` is now `test_all_absent_give_none` (control module voltage only); `test_present_values_carry_through` loses three assertions.
- `regression/fixtures/`, edited as text: `case_01_stabilised_idle_healthy.json` and `case_07_omitted_bank_default.json` lose the load and MAP keys, `case_03_cold_engine_frozen.json` and
  `case_04_stress_idle_clinical.json` the load key, `case_05_maf_only_backcalc.json` the MAP key.

## Commands executed
The First action, the Preconditions (run only at the finish: `checked`, no `MISSING`), all seven Verification steps on `e9bcfcf5` and on `17f6694c`; `resync_register.py --register rest-code --base e9bcfcf5 --apply --drop-gone`;
`facts.py build` and `check`; `check_code_claims.py --group rest`; `v7_impact.py` on exported trees in `C:/4DApp/recheck/scratch/t1358/`; ruff, pyright, `isolation.py`.

## Validation evidence

| step | base `e9bcfcf5` | after `17f6694c` |
|---|---|---|
| 1 obdlab | `576 passed` | `565 passed` |
| 2 wired | `401 passed` | `401 passed` |
| 3 ui | `214 passed` | `214 passed` |
| 4 v7 | `125/270 passed (46.30%)` | `125/270 passed (46.30%)` |
| 5 register sweep | `49 passed` | `49 passed` |
| 6 check_case | `31 passed` | `31 passed`, and no `KeyError: 'manifold_vacuum_kpa'` at import |
| 7 status | T-AUD-1361 files only | this row's reports before their commit, and T-AUD-1361 files |

No suite summary line held `failed` or `error`. The "after" runs also hold the T-AUD-1361 commits; the v7 record comparison isolates this row (parent of `2bdda37f` against `2bdda37f`).

## Criteria

| # | result | evidence |
|---|---|---|
| 1 | MET | 576 to 565 (-11), no `failed`; the 11 cases are named above |
| 2 | MET | wired 401 and ui 214, both equal to base, no `failed` |
| 3 | MET | `125/270` before and after; on exported trees 0 of 586 records differ in any field, and each tree's `obdlab` has its own payload (22 fields, then 16) |
| 4 | MET | sweep `49 passed`; `CLAIMS OK group=rest candidates 358 covered claims 394` |
| 5 | MET | `git show --stat` of both commits lists only paths in Files to touch; the last commit holds the two reports and the blocker record that the header authorises |

## Decisions the task did not specify
1. I applied the survey's own row 6 diff (`trees/r5` to `trees/r6`), plus R1b.
2. Beyond that diff, I corrected text that the cut made false or dead, only in files of row 6: the `payload.py` module docstring (it listed the deleted fields), docstrings and step comments in the
   re-pinned tests, variables left unused, and one section heading left with no test.
3. `check_case.py` gets a small helper, `_sensor_bounds`, beside `_field_bounds`, and the comment above `OBD_RANGES` names the new source.
4. I committed with an explicit pathspec, because T-AUD-1361 had staged its own files in the shared index at that moment. `git show --stat` shows that neither row holds the other's files.
5. The scripts and two exported trees are in `C:/4DApp/recheck/scratch/t1358/`. The folder can be deleted after review.

## Pre-existing changes preserved
The tree was clean at the start. T-AUD-1361 ran beside this row: its commits `0dd3c01d` and `5c859c5e`, the correction commit `077b37ba` and its report files are untouched.

## Rollback
`git revert` of this row's commits, newest first. This row pushed nothing. If a later row has rebuilt the facts by then, run `facts.py build` instead of reverting `FACTS.csv` and `FACT_MEMBERS.csv`.

## Remaining risks or uncertainties
- **Old audit probes:** 17 Python files under `audit/` name both OBDLab and one of the six names. Uses as an input still work; a probe that reads one of the output fields will break.
  They are outside the write scope and I did not run them.
- **Docs:** the OBDLab docs still name the six output fields, and `OW0046` still states the load field's range. They stay until T-AUD-1360 (R4).
- **Register text:** the `suspect` note of `RK0394` and line 15 of `mismatch_triage.csv` and `triage_input.csv` still cite the dropped `RK0088`. No checker reads these links, and the two triage files are
  outside the write scope, so I left them.

## Branch and log
`077b37ba`, `0dd3c01d` and `5c859c5e` are not from this row.
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline e9bcfcf5..HEAD      (before the commit that holds this file)
17f6694c chore(T-AUD-1358): rest-code register resync (13 moved, RK0079, RK0081, RK0088 and RK0089 dropped with their crosscheck rows and two same_as); facts rebuilt, 2144
5c859c5e chore(T-AUD-1361): gaslab-code register resync (19 moved, none dropped); facts rebuilt, unchanged
2bdda37f refactor(T-AUD-1358): delete OBDLab's six unread payload echo fields (load, MAP, IAT, TPS, misfire counts, LTFT cells); check_case reads the MAP range from the bounds JSON
0dd3c01d refactor(T-AUD-1361): delete GASLab TIMING_RETARDED and FLAT_CAMSHAFT (no box, no emitter); harness HC range 30000 and pins to 29 boxes, 19 fields
077b37ba T-AUD-1361 correction 1 (B153)
```
