# Result

## Status
completed

## Summary
COMLab's inbound `VehicleDNA` request path and `HorizonContext` are deleted. No production caller reached them. Every suite keeps its
count less 39 deleted comlab tests, and v7 does not move.

## Files changed
- `232ca954` code: `ingestion.py`, `fault_atlas_router.py`, `horizon_context_injector.py`, and 10 comlab test files.
- `9da13059` register: `candidates_comlab.csv`, `claims_comlab.csv`, `crosscheck_comlab.csv`, `comlab_docs_claims.csv`, `RULINGS.csv`,
  `FACTS.csv`, `FACT_MEMBERS.csv`.
- Last commit: this file and the progress note.

### Deleted tests (39, all in `labs/comlab/tests`)
| file | deleted | count |
|---|---|---|
| `unit/test_t_aud_4l_inbound_vehicle_dna.py` | whole file | 5 |
| `test_t_aud_778_d1.py` | whole file (the `vehicle_dna` derivation) | 2 |
| `unit/test_t_aud_717_err_contract_003.py` | whole file (`EmissionsConfiguration`) | 5 |
| `e2e/test_error_codes.py` | `TestErrContract002` (`VinDNA` validator) | 4 |
| `unit/test_horizon_context_injector.py` | `TestHorizonFromEuro` 7, `TestHorizonContext` 2, and from `TestFromVehicleDNA`: `test_reads_resolved_horizon_from_vin_dna`, `test_reads_cylinder_count`, `test_reads_number_of_banks`, `test_modern_returns_aggregator_mask`, `test_mask_is_equal_not_shared` | 14 |
| `unit/test_t_aud_1000_request_downstream_o2.py` | `test_vehicle_dna_with_matching_downstream_o2_present_validates` x2, `test_vehicle_dna_conflicting_downstream_o2_present_raises_err_contract_002` x2, `test_vehicle_dna_omitted_downstream_o2_present_falls_back_in_router` | 5 |
| `unit/test_t_aud_393_payload_displacement.py` | `test_vehicle_dna_displacement_reaches_metadata` | 1 |
| `unit/test_t_aud_407_payload_cylinders.py` | `test_none_confidence_vehicle_dna_count_is_unknown` | 1 |
| `unit/test_t_aud_671_d11_stage_d.py` | `test_vehicle_dna_request_reaches_stage_d` | 1 |
| `unit/test_t_aud_671_d12_injector_copy.py` | `test_mutating_returned_mask_does_not_change_next_call` | 1 |

### Edited tests (setup only)
- `test_t_aud_393`: `test_sanitized_payload_carries_displacement` builds `SessionMetadata` directly.
- `test_t_aud_407`: `test_unknown_count_is_none_in_payload` and `test_vehicle_dna_count_reaches_metadata_and_payload` build
  `SessionMetadata` directly. The second is renamed `test_decoded_count_reaches_metadata_and_payload`; its expected value 4 is unchanged.
- `test_t_aud_671_d12`: `test_modern_mask_lambda_tolerance_matches_aggregator` reads the mask from `_load_masks()`.
- `test_horizon_context_injector`: `test_legacy_still_loads_era_mask` and `test_adaptive_still_loads_era_mask` read `_load_masks()`; their
  class is renamed `TestMaskLoading`.

## Commands executed
The task's First action, Preconditions and Verification (on the base and at `9da13059`); `resync_register.py` (dry run, then `--apply
--drop-gone`); `facts.py build` and `check`; `check_code_claims.py --group comlab`; ruff; pyright; `audit/tools/isolation.py`.

## Validation evidence
| step | base `ee150f21` | `9da13059` |
|---|---|---|
| 1 comlab | 1635 passed, 5 skipped | 1596 passed, 5 skipped |
| 2 wired | 403 passed | 403 passed |
| 3 ui | 214 passed | 214 passed |
| 4 dnalab | 27 passed | 27 passed |
| 5 v7 | 125/270 (46.30%) | 125/270 (46.30%) |
| 6 sweep | 49 passed | 49 passed |

No suite summary reports `failed` or `error`. `ruff --select S` gives 1 error, the `assert` in `_load_masks()`, which is on the base too.

Branch: `audit-T-AUD-fixes-20261211`. `git log --oneline ee150f21..HEAD` before the last commit:
```
9da13059 chore(T-AUD-1343): comlab-code register resync (57 moved, 7 gone dropped); CK0151 ruling re-anchored to CK0157; facts rebuilt
232ca954 refactor(T-AUD-1343): delete COMLab's inbound VehicleDNA path and HorizonContext (no production caller)
202ad5a7 T-AUD-1308: author (OBD G1 slices 1+2; after 1343)
a1e5e186 Ledger: T-AUD-1349 accepted
98b02824 Ledger: T-AUD-1349 survey rulings; OBD G1 slices 1355-1360 registered; T-AUD-1354 done
bb6b036b T-AUD-1354 (t1, inline): test_g_range_2500_fail expects the 30000 cap of T-AUD-1307 (30001 refused; 25000 is valid); 31 passed
```
The other four commits are not from this session; they landed on the branch while this row ran.

## Criteria
| # | result | evidence |
|---|---|---|
| 1 | MET | the grep prints one line, a docstring: `labs/comlab/comlab/schemas/vocabulary.py:673:    Source: SEMANTIC_CONTRACT.md §8; lld: §3.2 AirMeteringArchitecture.` |
| 2 | MET | table above; 1635 - 39 = 1596, each deleted test named |
| 3 | MET | 125/270 on both |
| 4 | MET | `49 passed`; `CLAIMS OK group=comlab candidates 691 covered claims 741` |
| 5 | MET | `git show --name-only` of `232ca954` and `9da13059` lists only authorised paths; the last commit holds only this file and the note |

## Decisions the task did not specify
1. The validator `_metadata_from_vehicle_dna` is deleted. R1 does not name it, but it is the path itself, it needs `VehicleDNA`, and
   `patch_g5.py` cuts it.
2. `HorizonContextInjector._horizon_from_euro` is deleted with its 7 tests. R1 does not name it; `patch_g5.py` cuts it and it has no
   production caller. To keep it, restore the method and `TestHorizonFromEuro` from `ee150f21`.
3. The VIN-length ruling moved from CK0151 to CK0157, because its fact was left `OPEN`.
4. `same_as` cells inside `claims_comlab.csv` are cleared too, not only those in `labaudit/`.
5. One test and one test class are renamed, because their names cited the deleted path.

## Pre-existing changes preserved
`apps/wired/audit_tasks/progress_notes/T-AUD-1341.blocker.json` (untracked, another row) is not touched. It is the only expected Step 7 line.

## Rollback
`git revert` this row's last commit, `9da13059` and `232ca954`, in that order.

## Remaining risks or uncertainties
- A request that sends only `vehicle_dna` now fails with `metadata` missing (probed). If it sends both, `vehicle_dna` is ignored (Pydantic
  default, not probed); before, that was refused.
- `test_t_aud_4l` also asserted that `SessionMetadata` has no `air_metering_strategy` field (T-AUD-187). R2 names the file for deletion, so
  that assertion is gone.
- The enums `PrimaryLoadCalculation` and `UpstreamO2Type` are now named in comlab and apps only where they are defined and in
  `schemas/__init__.py`. Left: outside R1.
- `docs/COMLab_LLD.md` still describes the deleted models (docs are T-AUD-1347).
- `audit/tools/baseline.sh` and the audit probes: NOT RUN (not in the task's Verification).
