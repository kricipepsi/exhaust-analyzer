# Result

## Status
completed

## Summary
Removed the readerless `decel_co_pct` field from COMLab's `GasLabPayload` (R1), `_PID_DISPATCH` (R2), wired `composition.py` (R3), and `v7/load_corpus.py` (R4), and added unit tests in `test_t_aud_205_decel_co_not_mirrored.py` (R5) confirming `decel_co_pct` is absent from `GasLabPayload.model_fields` and ignored when passed in input payloads.

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-07T17:40:47Z | 2026-12-07T17:41:56Z | 1.1 | ABSENT |

## Files changed
- `labs/comlab/comlab/schemas/ingestion.py` (MODIFY — R1)
- `labs/comlab/registry/integration_shim.py` (MODIFY — R2)
- `apps/wired/wired/composition.py` (MODIFY — R3)
- `apps/wired/v7/load_corpus.py` (MODIFY — R4)
- `labs/comlab/tests/unit/test_t_aud_205_decel_co_not_mirrored.py` (CREATE — R5)
- `apps/wired/audit_tasks/progress_notes/T-AUD-205.md` (CREATE)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-205.md` (CREATE)

## Commands executed
- First action & preconditions check (`git branch --show-current`, `git status --porcelain`, `decel_co` count check, precondition file existence check)
- R6 red gate: `C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q tests/unit/test_t_aud_205_decel_co_not_mirrored.py` (before R1)
- Step 1: `C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q tests/unit/test_t_aud_205_decel_co_not_mirrored.py` (after R1-R4)
- Step 2: COMLab `tests registry`, `apps/wired/tests`, `apps/ui`, and `git checkout -- labs/comlab/registry/docs/case_library.html`
- Step 3: `C:/4DApp/.venv-loop/Scripts/ruff.exe check --no-cache` on the 5 `.py` files, `decel_co` count check, and `git status --porcelain`

## Validation evidence
- R6 before R1: `2 failed in 0.59s` (`test_decel_co_pct_not_in_gaslab_payload_fields` and `test_gaslab_payload_ignores_decel_co_pct_when_sent` failed as expected while `decel_co_pct` was still on `GasLabPayload`).
- Step 1 after R1-R4: `2 passed in 0.63s`.
- Step 2 COMLab: `931 passed, 5 skipped in 12.12s`.
- Step 2 wired: `195 passed in 10.52s`.
- Step 2 UI: `80 passed in 7.31s`.
- Step 3 ruff: `All checks passed!`.
- Step 3 `decel_co` counts: `labs/comlab/comlab/schemas/ingestion.py:1`, `labs/comlab/registry/integration_shim.py:0`, `apps/wired/wired/composition.py:0`, `apps/wired/v7/load_corpus.py:0`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 printed `2 passed in 0.63s` (P1 after); progress note holds R6 before-output (`2 failed in 0.59s`). |
| 2 | MET | Step 2 printed COMLab `931 passed, 5 skipped in 12.12s`, wired `195 passed in 10.52s`, UI `80 passed in 7.31s` (P2 after). |
| 3 | MET | Step 3 printed `All checks passed!` and `decel_co` counts `1, 0, 0, 0` (P3). |

## Decisions the task did not specify
none

## Pre-existing changes preserved
none (working tree started clean)

## Rollback
`git restore labs/comlab/comlab/schemas/ingestion.py labs/comlab/registry/integration_shim.py apps/wired/wired/composition.py apps/wired/v7/load_corpus.py` and remove the untracked test, progress note, and result files.

## Remaining risks or uncertainties
none (Cowork runs the v7 corpus check at review per `### Out of scope ###`).
