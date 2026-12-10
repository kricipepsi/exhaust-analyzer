# Result

## Status
completed

## Summary
A real VIN decode's engine displacement now reaches the rule engine. The path is `SessionMetadata.engine_displacement_liters`
(R1, both the wired `_build_metadata` path and the COMLab `vehicle_dna` path), then the sanitized payload `metadata` (R3).
The registry computes the derived pid `maf_per_litre` = freeze-frame `maf_gps` / litres (R4). When the litres are
unknown, the pid is `None`. The fallback DNA (confidence `NONE`) and a value of 0 L send `None` (R2). No rule reads the pid yet, and the v7 corpus does not move.

## Files changed
- `labs/comlab/comlab/schemas/ingestion.py` (R1: field and comment; `vehicle_dna` branch passes the VinDNA litres)
- `apps/wired/wired/composition.py` (R2: `_build_metadata` only)
- `labs/comlab/comlab/core/lab_pipeline_aggregator.py` (R3: one metadata key)
- `labs/comlab/registry/integration_shim.py` (R4: `_PID_DISPATCH` entry, `"derived"` branch, `_maf_per_litre`, `_resolve_derived`)
- NEW `labs/comlab/registry/tests/test_t_aud_393_maf_per_litre.py` (6 tests)
- NEW `apps/wired/tests/test_t_aud_393_displacement_metadata.py` (3 tests)
- NEW `labs/comlab/tests/unit/test_t_aud_393_payload_displacement.py` (2 tests)
- NEW `apps/wired/audit_tasks/progress_notes/T-AUD-393.md`, this RESULT

## Commands executed
First action, Preconditions, Verification steps 1-4 (baseline and after), apps/ui gate, red runs of the 3 new files on
BASE, `py_compile`, `py -m ruff check` (plus `--select S`), `py -m pyright --pythonpath ...`, deployed-layout import
sanity, anti-orphan grep, `grep -c "or 2.0"` on the shim. The exact lines are in the progress note.

## Validation evidence
- Step 1: base `1015 passed, 5 skipped` -> `1023 passed, 5 skipped in 9.24s`. No failed, no warning.
- Step 2: base `200 passed` -> `203 passed in 8.06s`. No failed.
- Step 3: the counts block (91/156/8/111/75/5) is the same for BASE_RUN `20261210_135701` and the new run `20261210_140016`.
- Step 4: `compared 314`, no line before it.
- Step 5: `git status --porcelain` empty after the final commit.
- apps/ui (report-only): `138 passed` (= P3).
- The previous decisive failure is gone: on BASE the new tests failed with `ImportError: cannot import name '_maf_per_litre'`,
  `AttributeError: 'SessionMetadata' object has no attribute 'engine_displacement_liters'` and
  `KeyError: 'engine_displacement_liters'`. After the change, all 11 pass.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | The red lines on BASE are in the note (b). After: step 1 `1023 passed, 5 skipped`, step 2 `203 passed`, no failed. |
| 2 | MET | Step 4 prints only `compared 314`. Step 3 counts equal the BASE_RUN counts. |
| 3 | MET | `grep -c "or 2.0" labs/comlab/registry/integration_shim.py`: `0` on BASE, `0` after. |
| 4 | MET | `git status --porcelain` empty after the docs commit. |

## Decisions the task did not specify
- R2 guard order: `float(litres)` only when the value is not `None`, then `> 0` and `confidence != "NONE"`. A missing key gives `None`.
- Aggregator test: `_build_sanitized_payload(req, LabRoutingDirective(), Horizon.ADAPTIVE, "FULL_FUSION")`. The directive
  and the mode are only stored, so any valid value works. The test drops `gas_lab_output`, because the reused `_gas()` fixture
  (model_construct) makes `model_dump` emit a pydantic serializer warning.
- The wired fallback test asserts that the fallback has a `resolved_horizon` ("with a `resolved_horizon`" in R5).
- The progress note and this RESULT are committed on the task branch. Step 5 requires a clean tree.

## Pre-existing changes preserved
None. The tree was clean at the First action. Untracked v7 run folders are git-ignored.

## Rollback
On `audit-T-AUD-393`: `git revert 7575f9e1` (code and tests). The docs commit adds only the note and this RESULT.

## Remaining risks or uncertainties
- BASE is `7c1b8c80`, one task-authoring commit above the pinned `84538e05`. P1 and P2 reproduce exactly.
- 7 pyright errors in `composition.py` (271, 647-657) and the aggregator (346) are on lines that this diff does not change.
  They are pre-existing. I did not run pyright on BASE to confirm the count.
- `maf_per_litre` has no rule reader until T-AUD-394.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-393
$ git -C repo log --oneline 7c1b8c80..HEAD   (before the docs commit)
7575f9e1 feat(T-AUD-393): displacement to rule engine; derived pid maf_per_litre (None when unknown)
```
The docs commit (note and RESULT) follows on the same branch.
