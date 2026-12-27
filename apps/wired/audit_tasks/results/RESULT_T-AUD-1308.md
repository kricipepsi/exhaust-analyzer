# Result

## Status
completed

## Summary
OBDLab's MAF linearity unit (LIN) and volumetric-efficiency unit (VE) are deleted with their outputs, enums, error class and tests.
No diagnosis changed: 0 of 586 v7 records moved. OBDLab goes from 675 to 608 tests, as the survey predicted.

## Files changed
- `7ac28556` LIN (9 files, +8 -356): `core/maf_linearity.py` deleted; `obdlab/__init__.py`, `core/__init__.py`, `core/sensor_signal_translator.py`, `schemas/payload.py`; 4 test files.
- `74a49c97` VE (28 files, +26 -1302): `core/ve_engine.py` deleted; `core/__init__.py`, `core/exceptions.py`, `core/sensor_signal_translator.py`, `schemas/__init__.py`, `schemas/payload.py`, `schemas/vocabulary.py`; 21 test files.
- `ec0010fe` registers (7 files): `candidates_rest.csv`, `claims_rest.csv`, `crosscheck_obdlab.csv`, `obdlab_docs_claims.csv`, `RULINGS.csv`, `FACTS.csv`, `FACT_MEMBERS.csv`.
- Last commit: this file and the progress note.

### Deleted tests (67; paths from `labs/obdlab/tests/`)
Slice 1, 12 tests in two files:
- `unit/test_maf_linearity.py`: `test_calculate_w_theo`, `test_calculate_sensor_error_delta_clean`, `test_calculate_sensor_error_delta_dirty`, `test_translator_two_point_guard`, `test_translator_none_on_missing_dna`, `test_translator_none_on_alternative_strategy`, `test_emitter_discipline`, `test_translator_stateless_isolation`
- `unit/test_t_aud_674_d14_maf_zero_w_theo.py`: `test_zero_w_theo_abstains` (3 cases), `test_positive_w_theo_computes`

Slice 2, 55 tests (51 in seven files, 1 function, 3 parametrised cases):
- `unit/test_ve_engine.py`: `test_dual_branch_typical`, `test_map_only_branch_typical`, `test_maf_only_branch_typical`, `test_dual_high_rpm`, `test_dual_low_rpm_idle`, `test_dual_cold_iat`, `test_dual_hot_iat`, `test_dual_small_displacement`, `test_map_only_low_rpm`, `test_map_only_missing_map`, `test_maf_only_missing_maf`, `test_maf_only_zero_rpm`, `test_dual_missing_map_returns_unknown`, `test_dual_missing_displacement_returns_unknown`, `test_no_dna_defaults_to_dual_unknown`, `test_ve_idle_collapse_positive`, `test_ve_idle_collapse_negative_map_below_threshold`, `test_ve_idle_collapse_negative_wrong_bucket`, `test_maf_contamination_positive`, `test_maf_contamination_negative_tft_below_threshold`, `test_maf_contamination_negative_wrong_bucket`, `test_maf_contamination_regulatory_high_idle`, `test_ve_sensor_skew_positive`, `test_ve_sensor_skew_negative_turbo`, `test_ve_sensor_skew_negative_wrong_bucket`, `test_validity_valid_when_no_faults_triggered`, `test_validity_unknown_ve_none`, `test_expected_ve_known_entries`, `test_expected_ve_missing_entry_returns_none`, `test_all_three_branches_implemented`, `test_module_constants`
- `unit/test_ve_strategy_error.py`: `test_new_unknown_strategy_is_obdlab_error`, `test_new_error_has_its_own_class`, `test_pin_no_dna_view_still_computes`
- `unit/test_t_aud_674_d5_ve_validity_args.py`: `test_idle_collapse_fires_from_bucket_argument`, `test_sensor_skew_fires_for_naturally_aspirated`, `test_sensor_skew_not_for_turbo`
- `unit/test_t_aud_674_d7_ve_no_iat.py`: `test_no_iat_abstains`, `test_with_iat_computes`
- `test_t_aud_674_d6.py`: `test_zero_displacement_abstains`
- `unit/test_t_aud_690_ve_inputs.py`: `test_r1_iat_zero_uses_zero_c_not_25c`, `test_r2_zero_map_or_maf_at_running_rpm_is_unknown`, `test_r3_out_of_bound_ve_returns_unknown_and_warns`, `test_r4_maf_contamination_stress_idle_only`
- `test_t_aud_96_ve_skew.py`: `test_ve_skew_cutoff_is_85`
- in `unit/test_payload.py`: `test_ve_validity_unknown_when_analytics_frozen`
- in `unit/test_vocabulary.py`: `test_wiki_drift_guard` cases `VEValidity`, `NodeMAFStatus`, `NodeMAPStatus`

### Re-pinned tests
- `unit/test_payload.py`: `_canonical_kwargs` and `test_canonical_construction_round_trip` lose the deleted keys.
- `unit/test_sensor_signal_translator.py`: assertions on the VE outputs removed; `test_iat_tps_inputs_and_ground_trace` loses its VE step.
- `integration/test_pipeline_smoke.py`: 2 VE assertions removed.
- `pid_logset/test_pid_logset_wiring_gate.py`: `test_pid_logset_case` loses the `ve_validity` assertion; `test_coverage_matrix_and_aggregate_rate` loses block 5 and now counts with `is_default_shape` (2 of 41, 4.88 %).
- `pid_logset/logset.json` (41 lines removed as text) and regression fixtures 01, 02, 03, 05, 06, 07: VE keys removed.
- `conftest.py`, `fixtures/descriptor.py`: VE and LIN conditions and the `ve_idle_collapse` box removed.

## Commands executed
The First action, the Preconditions, all six Verification steps on `1a9ddf37` and on `ec0010fe`; `resync_register.py --register rest-code --base 1a9ddf37 --apply --drop-gone`;
`facts.py build`; `check_code_claims.py --group rest`; `v7_impact.py` and `v7_diff.py` on exported trees in `C:/4DApp/recheck/scratch/t1308/`; ruff, pyright, `isolation.py`.

## Validation evidence

| step | base `1a9ddf37` | after `ec0010fe` |
|---|---|---|
| 1 obdlab | `675 passed` | `608 passed` (663 after slice 1) |
| 2 wired | `403 passed` | `403 passed` |
| 3 ui | `214 passed` | `214 passed` |
| 4 v7 | `125/270 passed (46.30%)` | `125/270 passed (46.30%)` |
| 5 register sweep | `49 passed` | `49 passed` |
| 6 status | T-AUD-1341 blocker file | T-AUD-1341 blocker file, and this row's note before its commit |

No suite summary line held `failed` or `error`.

## Criteria

| # | result | evidence |
|---|---|---|
| 1 | MET | 675 to 608 (-67), no `failed`; every deleted test is named above |
| 2 | MET | wired 403 and ui 214, equal to base |
| 3 | MET | `125/270` on both exported trees; 0 of 586 records differ in any field; each run loaded its own tree's `obdlab` (32 fields, then 26) |
| 4 | MET | sweep `49 passed`; `CLAIMS OK group=rest candidates 365 covered claims 401` |
| 5 | MET | `git show --name-only` of the three commits lists only paths in Files to touch; the last commit holds the two reports |

## Decisions the task did not specify
1. The logset gate imports and calls `is_default_shape`. The survey copy repeated its conditions inline. The result is the same, 2 of 41.
2. Docstrings and comments in the listed files that named deleted outputs are corrected. The payload docstring no longer states a field count: it said 31 and the model had 32. The translator steps are renumbered 1-6.
3. Four `OPEN` facts had been closed by a verdict on a dropped claim, not by a ruling. I carried each verdict over as a `RULINGS.csv` row with the same status and evidence (OW0071, OW0115, OW0116, OW0118). The `row` cell names the task that made the verdict.
4. CW0082 (COMLab wiki, `ve_pct` envelope) changed from `PARTLY` to `DESIGN_PARAMETER` in the rebuild. R3 re-anchors only `OPEN` facts, so I left it.
5. I put helper scripts and the two exported trees in `C:/4DApp/recheck/scratch/t1308/`, from Bash. `impl_guard` later refused a Write to that folder, because it is not in Files to touch; I wrote nothing more there. The folder can be deleted after review.

## Pre-existing changes preserved
`apps/wired/audit_tasks/progress_notes/T-AUD-1341.blocker.json` (untracked, another row) is untouched.

## Rollback
`git revert` of this row's commits, newest first. Nothing was pushed.

## Remaining risks or uncertainties
- **Old audit probes:** 14 files under `audit/` name the deleted modules or enums (for example `audit/logic_20261213/probes/T-AUD-674/D5.py`, `audit/scratch/D1/test_d1_probes.py`). Those that import them will fail at import. They are outside the write scope and I did not run them.
- **The logset gate has a thin margin:** 2 of 41 is 4.88 % against a 5 % limit. One non-default case fewer makes it fail.
- **Leftover names outside the listed files:** `composition.py:815` cites `ve_engine.py`, `semantic_consistency_checker.py:31` names `VEEngine`, two generative tests keep a `ve_idle_collapse` key, and `tests/scripts/project_obdlab_cases.py` keeps the VE column names. No suite failed because of them.
- Docs and wiki still describe both units, as ruled in R4 (T-AUD-1360).

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 1a9ddf37..HEAD      (before the commit that holds this file)
ec0010fe chore(T-AUD-1308): rest-code register resync (20 moved, 43 gone dropped); 8 decisions re-anchored to surviving claims; facts rebuilt
74a49c97 refactor(T-AUD-1308): delete OBDLab's volumetric-efficiency unit (ve_pct, ve_validity, maf_status, map_status; no production reader)
7ac28556 refactor(T-AUD-1308): delete OBDLab's MAF linearity unit (w_theo, sensor_error_delta; no production reader)
```
