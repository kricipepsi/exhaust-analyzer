# Result

## Status
completed

## Summary
OBDLab no longer computes or emits `lambda_perception_delta`, `total_trim_correction_delta_b2` and `per_bank_trim_delta`, and no longer reads `commanded_equivalence_ratio`.
`TrimVectorAggregator.aggregate` now returns only the bank-1 sum; a null, bool or non-finite bank-2 trim is still refused. No diagnosis changed: 0 of 586 v7 records moved.
OBDLab goes from 604 to 594 tests, as the survey predicted.

## Files changed
- `d9b73e18` deletion (15 files, +24 -385):
  - production: `core/sensor_signal_translator.py`, `core/trim_vector_aggregator.py`, `schemas/payload.py` in `labs/obdlab/obdlab/`;
  - tests: 12 files in `labs/obdlab/tests/`.
- `5a6c6209` register (3 files): `candidates_rest.csv`, `claims_rest.csv`, `crosscheck_obdlab.csv`.
- Last commit: this file and the progress note.

### Deleted tests (10 cases; paths from `labs/obdlab/tests/`)
- `test_t_aud_674_d12.py` (file): `test_commanded_equivalence_ratio_rejects_bool_and_non_finite` (bool, nan, inf).
- `unit/test_ecu_perception_delta.py` (file): `test_narrowband_delta_none`, `test_wideband_missing_commanded_delta_none`, `test_wideband_with_commanded_delta`,
  `test_commanded_non_numeric_raises`, `test_emitter_discipline_no_verdict`.
- `unit/test_bank_asym.py`: `test_single_bank_trim_delta_is_none`, `test_v_engine_trim_delta_is_float`.

### Re-pinned tests
- `unit/test_payload.py::test_canonical_construction_round_trip`: loses the three keys.
- `unit/test_sensor_signal_translator.py`: `test_frozen_payload_has_no_lambda` and `test_2_bank_payload` lose one assertion each; the first also loses its commanded input.
- `integration/test_pipeline_smoke.py::test_smoke_2_bank_v_engine`: loses the bank-2 sum assertion.
- `test_t_aud_674_d16.py::test_int_bank2_trims_give_float`, and in `unit/test_trim_vector_aggregator.py` `test_one_bank_aggregation`, `test_two_bank_aggregation` and
  `test_bank2_none_ignored_when_banks_1`: return shape.
- `generative/test_boundary.py` and `generative/test_combinatorial.py`: lose the boxes `lambda_delta_rich` and `lambda_delta_lean`.
- Shared fixtures: `conftest.py` and `fixtures/descriptor.py` lose those two boxes, `bank_asym` and the commanded input. `conftest.py` also loses the rule that bank-2 trims alone are a signal.

## Commands executed
The First action, the Preconditions, all six Verification steps on `f7f2f1f8` and on `5a6c6209`; `resync_register.py --register rest-code --base f7f2f1f8 --apply --drop-gone`;
`facts.py build`; `check_code_claims.py --group rest`; `v7_impact.py` and `v7_diff.py` on exported trees in `C:/4DApp/recheck/scratch/t1356/`; ruff, pyright, `isolation.py`.

## Validation evidence

| step | base `f7f2f1f8` | after `5a6c6209` |
|---|---|---|
| 1 obdlab | `604 passed` | `594 passed` |
| 2 wired | `401 passed` | `401 passed` |
| 3 ui | `214 passed` | `214 passed` |
| 4 v7 | `125/270 passed (46.30%)` | `125/270 passed (46.30%)` |
| 5 register sweep | `49 passed` | `49 passed` |
| 6 status | T-AUD-1353 files only | T-AUD-1353's note, blocker record and RESULT (untracked then, committed since in `6d961136`); and this row's note, before its commit |

No suite summary line held `failed` or `error`.

## Criteria

| # | result | evidence |
|---|---|---|
| 1 | MET | 604 to 594 (-10), no `failed`; the ten cases are named above |
| 2 | MET | wired 401 and ui 214, both equal to base, no `failed` |
| 3 | MET | `125/270` before and after; on exported trees 0 of 586 records differ in any field, and each run loaded its own tree's `obdlab` (26 payload fields, then 23) |
| 4 | MET | sweep `49 passed`; `CLAIMS OK group=rest candidates 364 covered claims 400` |
| 5 | MET | `git show --stat` of both commits lists only paths in Files to touch; the last commit holds the two reports |

## Decisions the task did not specify
1. `BASE` is `f7f2f1f8`, not the HEAD at my start (`db8475e7`): other commits landed on the branch while I read the task, and the baseline ran on `f7f2f1f8`.
2. I applied the survey's own row 4 diff (`trees/r3` to `trees/r4`). Two context lines, step comments with old numbers, were adapted; the change itself is the same.
3. Beyond that diff, I corrected text that the cut made false or dead, only in files of row 4: the `payload.py` module docstring, one unused import and one unused helper in
   `test_bank_asym.py` (and its module docstring), two docstrings in `test_trim_vector_aggregator.py`, one comment in `test_sensor_signal_translator.py`, one trailing space in `test_payload.py`.
4. `facts.py build` changed nothing and no claim was dropped, so the register commit has no `FACTS.csv`, `FACT_MEMBERS.csv` or `RULINGS.csv`.
5. The patch, helper scripts and two exported trees are in `C:/4DApp/recheck/scratch/t1356/`. The folder can be deleted after review.

## Pre-existing changes preserved
T-AUD-1353's files, modified, staged or untracked at different moments of this session. I committed by explicit path and never staged them.

## Rollback
`git revert` of this row's commits, newest first. This row pushed nothing.

## Remaining risks or uncertainties
- **Old audit probes:** `audit/logic_20261213/probes/T-AUD-674/D12.py` reads the deleted field and `D16.py` unpacks the old three-value return. Expect both to break. They are outside the write scope and I did not run them.
- **Leftover text:** `labs/obdlab/tests/pid_logset/signal_map.md` line 22 still names `total_trim_correction_delta_b2`. It is not in the row 4 list, so I left it; T-AUD-1360 could take it. Docs and wiki stay as ruled in R4.
- **One implicit check is gone:** a non-numeric or non-finite `commanded_equivalence_ratio` was refused on wideband cars. The survey found no sender of this input, so I expect no car to be affected.

## Branch and log
Three commits in this range belong to T-AUD-1353, which runs on the same branch.
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline f7f2f1f8..HEAD      (before the commit that holds this file)
6d961136 docs(T-AUD-1353): progress note, blocker record and RESULT (partial: e2e count pin outside scope)
5a6c6209 chore(T-AUD-1356): rest-code register resync (22 moved, none dropped); facts rebuilt, unchanged
947b6efd chore(T-AUD-1353): comlab-code register resync after correction 1; facts rebuilt, unchanged
7994e02d fix(T-AUD-1353): correction 1 (B152): restore the CT-006 TIMING_RETARDED row, the enum member and their tests
d9b73e18 refactor(T-AUD-1356): delete OBDLab's lambda_perception_delta, total_trim_correction_delta_b2 and per_bank_trim_delta (no reader, no sender)
```
