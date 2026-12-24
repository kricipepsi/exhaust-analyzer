# Result

## Status
partial

All R2–R7 deliverables are implemented and verified, and Verification steps 1, 3, 4, 5, 6 (`125/274`), 7, 8 (`49 passed`), and 9 match their exact after-states. Verification step 2 (`labs/obdlab`) is `1 failed, 674 passed` rather than `675 passed` because pre-existing `labs/obdlab/tests/unit/test_payload.py::test_canonical_construction_round_trip` hardcodes the old 31-key set on `OBDLivePayload.model_dump()` and is outside `### Files to touch ###`. That test was left untouched and recorded as a soft `SCOPE` blocker in `apps/wired/audit_tasks/progress_notes/T-AUD-1083.blocker.json`.

## Summary
- **OBDLab (R2):** Retained `O2NormalizationMode` from `O2Normalizer.normalize()` in `SensorSignalTranslator.translate()` (`None` when analytics are frozen) and emitted it as `o2_normalization_mode: O2NormalizationMode | None = None` on `OBDLivePayload`.
- **Contract & composition (R3):** Added `o2_reading_is_zone: bool = False` to COMLab's `OBDLiveDataPayload` (no cross-lab import); `apps/wired/wired/composition.py::_run_obdlab` sets it `True` for `NARROWBAND_VOLTAGE_TO_LAMBDA` and `WIDEBAND_NB_SIM_VOLTAGE_TO_LAMBDA`, else `False`.
- **Detector & aggregator (R4):** Added `_ZONE_BIAS_HIGH_MIN_LAMBDA = 1.05` and `_ZONE_BIAS_LOW_MAX_LAMBDA = 0.97` (`# wiki: OBDLab_KG_Wiki.md §11.4`) and `reading_is_zone: bool = False` to `perception_contradiction.detect()`. Zone-mapped readings suppress bias verdicts (`bias_verdict=None, guard_suppressed=True`) unless gas chemistry is on the opposite side of stoichiometric (`lambda_chem > 1.05` for biased high, `< 0.97` for biased low), so `registry/integration_shim._perception_guarded` treats the delta as absent for SF-001/SF-002. `LabPipelineAggregator.process()` forwards `request.obd_live_data.o2_reading_is_zone` (`False` when OBD data is absent). Updated `guard_suppressed` docstring to name both suppression reasons.
- **HLD (R6):** Added the zone-mapped reading rule sentence to `labs/comlab/docs/COMLab_HLD.md` §4.1 step 7.
- **Tests (R5):** Added `apps/wired/tests/test_t_aud_1083_zone_reading_bias.py` (7 parametrized cases through `wired.diagnose`) and `labs/comlab/tests/unit/test_t_aud_1083_zone_reading_detect.py` (6 unit cases on `detect`). Verified red gate on `BASE` and killed both R5 mutants (m1, m2).
- **Registers & facts (R7):** Resynced `comlab-code`, `rest-code`, and `comlab-docs` (`gone 0`), added `K3864`/`K3865`, `CK1684`/`CK1685` (`same_as=W0416`/`W0411`), and `crosscheck_comlab.csv` `CODE_ONLY` rows (`OW0157`/`OW0155`), and rebuilt `FACTS.csv` / `FACT_MEMBERS.csv` via `facts.py build`.
- **v7 Accuracy Cases:**
  - Before (`BASE` `6e612397`): `Accuracy Cases: 123/274 passed (44.89%)`
  - After: `Accuracy Cases: 125/274 passed (45.62%)`
- **Time:**

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-24T15:50:33Z | 2026-12-24T16:04:52Z | 14.3 | ABSENT |

## Files changed
- `labs/obdlab/obdlab/core/sensor_signal_translator.py` (modified: R2)
- `labs/obdlab/obdlab/schemas/payload.py` (modified: R2)
- `labs/comlab/comlab/schemas/ingestion.py` (modified: R3)
- `apps/wired/wired/composition.py` (modified: R3, `_run_obdlab` and imports only)
- `labs/comlab/comlab/core/perception_contradiction.py` (modified: R4)
- `labs/comlab/comlab/core/lab_pipeline_aggregator.py` (modified: R4)
- `labs/comlab/docs/COMLab_HLD.md` (modified: R6)
- `apps/wired/tests/test_t_aud_1083_zone_reading_bias.py` (created: R5a)
- `labs/comlab/tests/unit/test_t_aud_1083_zone_reading_detect.py` (created: R5b)
- `apps/wired/audit_tasks/codeaudit/candidates_comlab.csv` (modified: R7)
- `apps/wired/audit_tasks/codeaudit/claims_comlab.csv` (modified: R7)
- `apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` (modified: R7)
- `apps/wired/audit_tasks/codeaudit/candidates_rest.csv` (modified: R7 resync)
- `apps/wired/audit_tasks/codeaudit/claims_rest.csv` (modified: R7 resync)
- `apps/wired/audit_tasks/codeaudit/crosscheck_obdlab.csv` (modified: R7 resync)
- `apps/wired/audit_tasks/codeaudit/crosscheck_wired.csv` (modified: R7 resync)
- `apps/wired/audit_tasks/labaudit/comlab_docs_candidates.csv` (modified: R7 resync)
- `apps/wired/audit_tasks/labaudit/comlab_docs_claims.csv` (modified: R7 resync)
- `labs/gaslab/audit_tasks/wikiaudit/FACTS.csv` (modified: R7 `facts.py build`)
- `labs/gaslab/audit_tasks/wikiaudit/FACT_MEMBERS.csv` (modified: R7 `facts.py build`)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1083.md` (created)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1083.blocker.json` (created: header-authorised soft blocker record)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1083.md` (created)

## Commands executed
- First action, preconditions, worktree Python import check, baseline Verification steps 2–6 and 8 on `BASE` (`6e612397`).
- Red gate on `BASE` for R5(a) and R5(b).
- Post-edit R5(a)/R5(b), `py_compile`, `ruff check`, `ruff check --select S`, `pyright`, anti-orphan grep, and mutants m1 and m2.
- Verification step 7 (`resync_register.py` for `comlab-code`, `rest-code`, `comlab-docs`), `facts.py build`, Verification steps 1–6, 8, 9, and `validate_blocker_record.py`.

## Validation evidence
- **Step 1 (R5 tests):**
  - BASE: R5(a) `3 failed, 4 passed in 1.85s` (the 3 NEW cases failed with `SF-001`, 4 PIN cases passed); R5(b) `5 failed, 1 passed in 0.68s` (`TypeError` on unknown `reading_is_zone`).
  - After: R5(a) `7 passed in 1.58s`; R5(b) `6 passed in 0.57s`.
- **Step 2 (`labs/obdlab`):**
  - BASE: `675 passed in 2.32s`.
  - After: `1 failed, 674 passed in 2.40s` (`FAILED tests/unit/test_payload.py::test_canonical_construction_round_trip` — extra key `'o2_normalization_mode'`; soft `SCOPE` blocker).
- **Step 3 (`labs/comlab`):**
  - BASE: `1374 passed, 5 skipped in 12.27s`.
  - After: `1380 passed, 5 skipped in 12.65s`; `git restore labs/comlab/registry/docs/case_library.html` restored cleanly.
- **Step 4 (`apps/wired`):**
  - BASE: `349 passed in 82.00s`.
  - After: `356 passed in 81.97s`.
- **Step 5 (`apps/ui`):**
  - BASE: `188 passed in 30.66s`.
  - After: `188 passed in 30.53s`.
- **Step 6 (`v7/run_suite.py`):**
  - BASE: `Accuracy Cases: 123/274 passed (44.89%)`.
  - After: `Accuracy Cases: 125/274 passed (45.62%)`.
- **Step 7 (`resync_register.py`):**
  - `RESYNC comlab-code base=6e612397be59d137102059b2712671e13d526e86 moved 47 changed 0 gone 0 claims re-keyed 41 crosscheck rows 22`
  - `RESYNC rest-code base=6e612397be59d137102059b2712671e13d526e86 moved 70 changed 0 gone 0 claims re-keyed 93 crosscheck rows 85`
  - `RESYNC comlab-docs base=6e612397be59d137102059b2712671e13d526e86 moved 174 changed 1 gone 0 claims re-keyed 75 crosscheck rows 0`
- **Step 8 (`test_t_aud_654_register_sweep.py`):**
  - BASE: `49 passed in 13.64s`.
  - After (`facts.py build` + R7 rows): `49 passed in 14.35s`.
- **Step 9 (`git status --porcelain`):** shows only paths in `### Files to touch ###` plus `T-AUD-1083.blocker.json`.
- **Mutants:**
  - (m1) aggregator omits `reading_is_zone`: R5(a) `3 failed, 4 passed in 1.86s` (all 3 NEW cases fail with `SF-001`).
  - (m2) `guard_suppressed=False` on both new zone returns: R5(a) `3 failed, 4 passed in 1.68s` (all 3 NEW cases fail with `SF-001`); R5(b) `2 failed, 4 passed in 0.59s`.
- **Static checks:** `py_compile` exit 0; `ruff check` `All checks passed!`; `ruff check --select S` 0 findings in production `.py` files (only `S101` in the 2 new test files); `pyright` 0 new errors on any edited line.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | NOT MET | Steps 1 (`7 passed`, `6 passed`), 3 (`1380 passed, 5 skipped`), 4 (`356 passed`), 5 (`188 passed`), 6 (`125/274`), 7 (3 `RESYNC` with `gone 0`), 8 (`49 passed`), and 9 match their after-states; Step 2 is `1 failed, 674 passed` due to out-of-scope `labs/obdlab/tests/unit/test_payload.py::test_canonical_construction_round_trip` (soft `SCOPE` blocker in `T-AUD-1083.blocker.json`). |
| 2 | MET | Red gate on `BASE` (`6e612397`) + R5 only: R5(a) `3 failed, 4 passed` (all 3 NEW cases failed with `SF-001`, all 4 PIN cases passed); R5(b) `5 failed, 1 passed` (`TypeError` on unknown `reading_is_zone`). |
| 3 | MET | Mutant (m1): R5(a) `3 failed, 4 passed` (all 3 NEW cases failed with `SF-001`). Mutant (m2): R5(a) `3 failed, 4 passed` and R5(b) `2 failed, 4 passed`. |
| 4 | MET | `git status --porcelain` contains only paths in `### Files to touch ###` plus header-authorised `apps/wired/audit_tasks/progress_notes/T-AUD-1083.blocker.json`. |

## Decisions the task did not specify
- **`same_as` on `CK1684`/`CK1685` in `claims_comlab.csv`:** Set `same_as` to `W0416` (`CK1684`, 1.05 — the `same_as` parent of `OW0157` in `F0206`) and `W0411` (`CK1685`, 0.97 — the `same_as` parent of `OW0155` in `F0324`), while keeping `crosscheck_comlab.csv` at `verdict=CODE_ONLY` with notes `"OBDLab wiki 11.4, OW0157"` and `"OBDLab wiki 11.4, OW0155"` per R7. Without `same_as`, `facts.py build` leaves `CK1684`/`CK1685` as two singleton `OPEN` facts (`RULINGS.csv` is not in write scope) and fails `test_facts_check_no_open_or_contradicted`; with `same_as`, they join the exact facts containing `OW0157`/`OW0155` and Step 8 passes `49 passed`.
- **Soft blocker on `labs/obdlab/tests/unit/test_payload.py`:** Did not modify `test_payload.py` because it is outside `### Files to touch ###`; recorded as a soft `SCOPE` blocker (`stopped: false`) in `T-AUD-1083.blocker.json`.

## Pre-existing changes preserved
None existed: `git status --porcelain` was empty at First action.

## Rollback
No commits were made in this worktree (per `T-AUD-1083.go.txt` lane rule). To discard all changes, run `git restore` on the modified files and delete the 5 untracked files (`test_t_aud_1083_zone_reading_bias.py`, `test_t_aud_1083_zone_reading_detect.py`, `T-AUD-1083.md`, `T-AUD-1083.blocker.json`, `RESULT_T-AUD-1083.md`).

## Remaining risks or uncertainties
- `labs/obdlab/tests/unit/test_payload.py::test_canonical_construction_round_trip` remains red (`1 failed, 674 passed`) until Cowork adds `"o2_normalization_mode"` to the expected key set at `labs/obdlab/tests/unit/test_payload.py:64` inline on promotion.
