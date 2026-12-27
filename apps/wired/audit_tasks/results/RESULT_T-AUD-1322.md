# Result

## Status
completed

## Summary
A decoded car now gets the same healthy lambda and CO window as any car. The certificate windows, their four DNA fields and wiring, and the
`TIMING_RETARDED` and `FLAT_CAMSHAFT` boxes are deleted. The base healthy car is `NORMAL_OPERATION` in basic, Citroen and BMW decodes.
v7 moves only `CSV-068` and `YAML-CSV68`, in full mode.

**One known cost to check:** healthy gas with NOx 60 and P0011 now gives `CT-007` at 0.9 in every mode; it gave no verdict before (Remaining risks).

## Files changed
- Code: `rule_engine.py`, `dna_view.py` (14 fields to 10), `gas_lab_ontology.yaml` (31 faults to 29), `composition.py`.
- New test: `test_t_aud_1322_one_lambda_window.py` (6 cases).
- Registers: candidates, claims and crosscheck of gaslab; candidates and claims of rest; `crosscheck_wired.csv`; `gaslab_docs_claims.csv`
  (5 `same_as` cleared: GD0274, 0275, 0276, 0278, 0279); wikiaudit `candidates.csv`, `claims.csv`, `RULINGS.csv`, `FACTS.csv`, `FACT_MEMBERS.csv`.
- 20 claims dropped: GK0030-0032, GK0139-0142, RK0292, W1548-1553, W1575-1580.

### Tests deleted (gaslab, 22 cases)
- Whole file `test_t_aud_673_d17.py` (3): the certificate lambda clamp.
- `test_rule_engine.py` (14): `test_normal_lambda_window_centres_on_v112`, `test_co_low_idle_ceiling_unchanged`,
  `test_coc_adjust_uses_euro_default_when_targets_none`, `test_coc_tighter_lambda_shrinks_normal_window`,
  `test_coc_co_target_blocks_borderline_normal`, `test_coc_classify_changes_verdict_with_tighter_target`,
  `test_coc_graceful_degradation_when_fields_absent`, `test_coc_shifted_lambda_admits_otherwise_rejected_lambda`,
  `test_per_vehicle_coc_overrides_euro_default`, `test_coc_lambda_clamped_to_sane_floor_ceiling`,
  `test_coc_overrides_only_at_high_confidence` (3), `test_coc_probe_reading_ignores_coc_below_high`.
- `test_dna_view.py` (1): `test_gas_lab_dna_view_rejects_invalid_lambda`.
- `test_resolution.py` (2): `test_flat_camshaft_vs_o2_sensor_resolves_deterministic`, `test_co_high_idle_falls_back_to_euro_default`.
- `test_t_aud_673_d3_specificity.py` (1): `test_timing_retarded_reading_keeps_timing_retarded`.
- `test_synthetic_grid_probes.py` (1): the `FLAT_CAMSHAFT` case of `test_each_hard_signature_appears`.

### Tests re-pinned (gaslab)
- `test_31_fault_entries` (now `test_29_fault_entries`), `test_loader_default_path_works`, `test_no_orphan_after_resolution`: 31 to 29.
- `test_dna_view.py`: `..._required_fields`, `..._optional_fields_default`, `test_view_matches_wiki_s1_4`: the 10 remaining fields.
- `test_specificity_pairs_have_differentiators` (now `test_o2_sensor_biased_low_has_differentiators`): the remaining fault, with its two edge types.
- `test_co_high_idle_does_not_move_cam_map_floor` (now `test_cam_map_co_floor_at_2500`): same floor 1.5 checks, without the certificate value.
- `test_box_edit_does_not_rescale_unrelated_fault` (2 cases): `O2_SENSOR_BIASED_HIGH` 11.1793 and `NORMAL_OPERATION` 2.1388.
- `test_euro2_loosens_co_ceiling`, `test_euro_default_is_euro4_when_absent`: the `co_low_idle=None` argument removed.
- `test_chemical_signature_30_values_emit`, `test_all_chemical_signature_values_reachable`: the two values are now expected to be absent.
- Text only: `test_specificity_prefers_narrowest_match`. `KNOWN_NEAR_IDENTICAL` in `test_validators.py` loses its two `FLAT_CAMSHAFT` pairs.
- Fixtures `descriptor.py` and `synthetic_grid.py`: the deleted fields, boxes and probe removed.

No comlab, wired or ui test needed a change.

## Commands executed
The seven Verification steps before and after; `v7_impact.py`, `v7_diff.py`, `gl_probes.py` on `git archive` exports; the mutant run;
`resync_register.py --base 5079b0b5 --apply --drop-gone` for the three registers; `facts.py build`; `check_code_claims.py` for gaslab and rest;
ruff; pyright; `isolation.py`. Raw outputs: `C:/4DApp/recheck/scratch/aud1322/`.

## Validation evidence
| step | base `5079b0b5` | after |
|---|---|---|
| 1 gaslab | 686 passed, 1 skipped | 670 passed, 1 skipped (-22 deleted, +6 new) |
| 2 comlab | 1635 passed, 5 skipped | 1635 passed, 5 skipped |
| 3 wired | 403 passed | 403 passed |
| 4 ui | 214 passed | 214 passed |
| 5 v7 | 125/270 | 125/270 |
| 6 register sweep | 49 passed | 49 passed |
| 7 `git status` | 2 files of other rows | the same 2 files, after this row's commits |

```
BASIC: moved 0 of 293           NEW FALSE-HEALTHY 0   right family 238 -> 238
FULL_CITROEN10: moved 2 of 293  NEW FALSE-HEALTHY 0   right family 235 -> 237
    CSV-068|FULL_CITROEN10: VL-002~ -> OPTIMAL_HEALTH~ (exp no_fault)
    YAML-CSV68|FULL_CITROEN10: VL-002~ -> OPTIMAL_HEALTH~ (exp no_fault)
```

The previous decisive failure is gone. On the base the healthy car read `TIMING_RETARDED` in both decodes. P0011 and P0016 on healthy gas gave
`CT-007 0.9` there and no verdict in basic mode. Now all three modes give `NORMAL_OPERATION`, and no verdict with either code.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | new file: 6 passed. With the base `rule_engine.py` and `dna_view.py` in a scratch export: `4 failed, 2 passed`, among them the healthy car with certificate lambda, with CO and with both |
| 2 | MET | no `failed` in the four suites; 686 - 22 + 6 = 670 |
| 3 | MET | output above, on `git archive` exports of `5079b0b5` and `f3dc3a56`; the harness printed module paths inside each export |
| 4 | MET | `49 passed`; `CLAIMS OK group=gaslab candidates 171 covered claims 174`; `CLAIMS OK group=rest candidates 401 covered claims 443` |
| 5 | MET | `git show --stat` of `f3dc3a56` and `c48d39b2` lists only paths in scope; the last commit holds the note and this file |

## Decisions the task did not specify
- The two yaml boxes were cut with their own section headers. `g1.py` as written would remove the headers of §7.14 and §7.18.
- The mutant restores the four DNA fields together with the function, because the function reads them.
- The new test passes the certificate values through `model_validate`. The view ignores unknown keys, so the same test fails on the old code and
  passes on the new code.
- The ruling of GK0139 moved to W0566, the claim GK0139 was `same_as`. Its fact was the only one left `OPEN`. The other five rulings of
  dropped claims were removed.
- The helper argument `confidence=` stays in about 50 gaslab test files. It has no effect now, and removing it would be a wide diff.

## Pre-existing changes preserved
`T-AUD-1341.blocker.json` and `T-AUD-1349.md` (other rows) were untracked at the start and still are. They were not edited or staged.

## Rollback
`git revert` this row's commits, newest first (list below).

## Remaining risks or uncertainties
- **NOx 60 with P0011 on healthy gas: no verdict became `CT-007 0.9` in all modes.** NOx 60 is above the healthy bound 50, and the state is now
  `UNCLASSIFIED`. The simplification report and the review both name this cost. The NOx bound is out of scope here.
- Three other readings that were a deleted state are now `UNCLASSIFIED`, with the same final verdict: healthy with NOx 60, HC 75 -> 35, and sum 14.01.
- COMLab references to the two states, not changed (R1). They have no producer now:
  - `integration_shim.py:313` (`FLAT_CAMSHAFT` family), `:1544` (`_SHARED_GAS_STATES`), `:1563` and `:1574` (the `FLAT_CAMSHAFT` exception);
  - `SUGGESTIVE` `TIMING_RETARDED` rows in CT-006, CF-005, EF-004, SF-005 and SF-006;
  - the enum values in `registry/schema_v2.py:56,60` and `comlab/schemas/vocabulary.py:271,275`.
- GASLab `contracts.py:53,57` and `family_map.py:42,46` keep both values with no producer. Neither file is in scope.
- `apps/wired/v7/load_corpus.py:144` still loads five `coc_*` inputs that nothing reads now.
- `labs/gaslab/docs/*` and `labs/gaslab/wiki/*` still describe the certificate window and the two states.
- `verdicts.csv` keeps rows for seven dropped claims: W1548, W1549 and W1575-1579. It is not in scope, and the sweep passes.
- pyright reports 7 errors in `composition.py`, the same ones as on the base.
- NOT RUN: `audit/tools/baseline.sh`, the audit probes under `audit/scratch/`.

## Time
implement, 2026-12-27T00:26:22Z to 2026-12-27T00:55:21Z, 29.0 min, context ABSENT (not shown).

## Branch and log
The commit that holds this file comes after these two.
```
audit-T-AUD-fixes-20261211
c48d39b2 chore(T-AUD-1322): resync the gaslab-code, rest-code and wiki registers and facts after the certificate window deletion
f3dc3a56 fix(T-AUD-1322): one healthy lambda and CO window for every car; certificate windows, TIMING_RETARDED and FLAT_CAMSHAFT boxes deleted
```
