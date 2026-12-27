# Result

## Status
completed

## Summary
OBDLab's DNA view no longer has `engine_displacement_liters`, `air_metering_strategy` and `induction_type`. Their two enums are deleted, and
composition no longer sends the fields. No diagnosis changed: 0 of 586 v7 records moved. OBDLab goes from 608 to 604 tests and wired from 403 to 401, as the survey predicted.

## Files changed
- `9c7f8d56` deletion (16 files, +3 -174):
  - production: `labs/obdlab/obdlab/schemas/dna_view.py`, `labs/obdlab/obdlab/schemas/__init__.py`, `apps/wired/wired/composition.py`;
  - tests: `apps/wired/tests/test_composition.py` and 12 files in `labs/obdlab/tests/`.
- `631e48d5` register (3 files): `candidates_rest.csv`, `claims_rest.csv`, `crosscheck_wired.csv`.
- Last commit: this file and the progress note.

### Deleted tests (6)
- `labs/obdlab/tests/unit/test_dna_view.py`: `test_dna_enum_member_count` and `test_dna_enum_values_in_wiki`, each for the anchors `AirMeteringStrategy` and `InductionType` (4 cases).
- `apps/wired/tests/test_composition.py`: `test_supercharged_projects_as_turbocharged`, `test_turbocharged_projects_unchanged`.

### Re-pinned tests (paths from `labs/obdlab/tests/`)
- `unit/test_dna_view.py`: `test_obd_lab_dna_view_fields`, `test_model_validate_round_trip_high_confidence`, `test_model_validate_defaults_on_minimal` and `test_model_validate_confidence_none` lose the three fields.
- `pid_logset/test_pid_logset_wiring_gate.py`: `test_coverage_matrix_and_aggregate_rate` loses block 1 (the three air metering strategies).
- DNA view arguments and imports only, no assertion changed: `test_t_aud_674_d12.py`, `test_t_aud_674_d4.py`, `integration/test_pipeline_smoke.py`, `unit/test_ecu_perception_delta.py`,
  `unit/test_o2_normalizer.py`, `unit/test_sensor_signal_translator.py`, `unit/test_t_aud_689_gate_contract.py`, `unit/test_t_aud_692_units.py`.
- Shared fixtures: `conftest.py` (also loses `build_air_metering_strategy`), `fixtures/descriptor.py`.

## Commands executed
The First action, the Preconditions, all six Verification steps on `703b8369` and on `631e48d5`; `resync_register.py --register rest-code --base 703b8369 --apply --drop-gone`;
`facts.py build`; `check_code_claims.py --group rest`; `v7_impact.py` and `v7_diff.py` on exported trees in `C:/4DApp/recheck/scratch/t1355/`; ruff, pyright, `isolation.py`.

## Validation evidence

| step | base `703b8369` | after `631e48d5` |
|---|---|---|
| 1 obdlab | `608 passed` | `604 passed` |
| 2 wired | `403 passed` | `401 passed` |
| 3 ui | `214 passed` | `214 passed` |
| 4 v7 | `125/270 passed (46.30%)` | `125/270 passed (46.30%)` |
| 5 register sweep | `49 passed` | `49 passed` |
| 6 status | no line | this row's note, before its commit |

No suite summary line held `failed` or `error`.

## Criteria

| # | result | evidence |
|---|---|---|
| 1 | MET | 608 to 604 (-4), no `failed`; the four cases are named above |
| 2 | MET | wired 403 to 401, both tests named; ui 214, equal to base |
| 3 | MET | `125/270` in the clone before and after; on exported trees 0 of 586 records differ in any field, and each run loaded its own tree's `obdlab` (9 DNA fields, then 6) |
| 4 | MET | sweep `49 passed`; `CLAIMS OK group=rest candidates 364 covered claims 400` |
| 5 | MET | `git show --name-only` of both commits lists only paths in Files to touch (see decision 2); the last commit holds the two reports |

## Decisions the task did not specify
1. I applied the survey's own row 3 diff (`trees/r2` to `trees/r3`) with `git apply`. It fits the base without a change.
2. The resync re-keyed `crosscheck_wired.csv`, because the moved claims are lines of `composition.py`. Files to touch allows the crosscheck CSVs "of rest and obdlab"; I read this file as part of the rest register.
3. `facts.py build` changed nothing, so the register commit has no `FACTS.csv`, `FACT_MEMBERS.csv` or `RULINGS.csv`. The one dropped claim, RK0295, was `NON_DOMAIN` and no other row named it.
4. The survey diff, helper scripts and the two exported trees are in `C:/4DApp/recheck/scratch/t1355/`. The folder can be deleted after review.

## Pre-existing changes preserved
None: the tree was clean at the start.

## Rollback
`git revert` of this row's commits, newest first. Nothing was pushed.

## Remaining risks or uncertainties
- **Old audit probes:** five in `audit/logic_20261213/probes/T-AUD-674/` (`D4`, `D5`, `D6`, `D7`, `D12`) and `audit/scratch/C3/test_c3_probes.py` name `AirMeteringStrategy` or `InductionType` and import from `obdlab.schemas`. They are likely to fail at import. They are outside the write scope and I did not run them.
- **Leftover test inputs outside the row 3 list:** some of the three names stay as unused keys in `test_pid_ingestion_validator.py`, `test_semantic_consistency_checker.py`, `test_state_bucketing.py`, `test_t_aud_691_idle_load.py`, the two generative tests, the logset JSON and the regression fixtures. The suite passes with them.
- **pyright:** 7 errors in `composition.py`, the same 7 on the base tree.
- **One implicit check is gone:** the OBDLab view used to raise on an unknown strategy or induction value. VINLab's own enums hold only values that the old code accepted, so I expect no decoded VIN to be affected.
- Docs and wiki still describe the fields, as ruled in R4 (T-AUD-1360).

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 703b8369..HEAD      (before the commit that holds this file)
631e48d5 chore(T-AUD-1355): rest-code register resync (44 moved, 1 gone dropped); facts rebuilt, unchanged
9c7f8d56 refactor(T-AUD-1355): delete OBDLab's DNA view fields engine_displacement_liters, air_metering_strategy, induction_type and 2 enums (no reader)
```
