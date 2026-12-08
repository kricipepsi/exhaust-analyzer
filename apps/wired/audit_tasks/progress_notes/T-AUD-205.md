# Progress Note — T-AUD-205

## Readiness challenge

- **(a) Starting state matches task:** Branch `agy/T-AUD-205` (worktree per `T-AUD-205.go.txt` override), `git status --porcelain` empty, `decel_co` count is `1` in each of `ingestion.py`, `integration_shim.py`, `composition.py`, and `load_corpus.py`, and all 5 precondition files exist (`checked`).
- **(b) Test fails for intended reason:** Before R1, `test_t_aud_205_decel_co_not_mirrored.py` fails on `"decel_co_pct" not in GasLabPayload.model_fields` because `decel_co_pct` is still declared on `GasLabPayload` (`ingestion.py:199`), while the ignore-on-input test passes (`1 failed, 1 passed`).
- **(c) Independently derived decisive expected value compared with test:** Removing `decel_co_pct` from `GasLabPayload` removes it from `model_fields`, and pydantic's default `extra="ignore"` ignores unknown keys on construction so `decel_co_pct` is absent from `model_dump()`, matching the `2 passed` target.
- **(d) No contradiction or missing decision prevents implementation:** None; R1-R6 and the worktree lane overrides in `T-AUD-205.go.txt` are unambiguous.
- **(e) Teach-back:** Remove `decel_co_pct` from `GasLabPayload`, `_PID_DISPATCH`, wired `composition.py`, and `v7/load_corpus.py` while keeping payloads that still send `decel_co_pct` valid. Decisive checks are `test_t_aud_205_decel_co_not_mirrored.py` (`1 failed, 1 passed` before R1, `2 passed` after), the COMLab/wired/UI suites, and `ruff` + `decel_co` grep counts (`1, 0, 0, 0`).

## Assumptions worked past
- None.

## R6 before-output
Ran step 1 before R1 (`tests/unit/test_t_aud_205_decel_co_not_mirrored.py`):
- Observed: `2 failed in 0.59s` (`test_decel_co_pct_not_in_gaslab_payload_fields` failed because `'decel_co_pct'` was still in `GasLabPayload.model_fields`; `test_gaslab_payload_ignores_decel_co_pct_when_sent` failed because `'decel_co_pct': 1.5` was still serialized by `payload.model_dump()` before R1 removed the field).

## VERIFICATION GATE
- Step 1 (`tests/unit/test_t_aud_205_decel_co_not_mirrored.py`): `2 passed in 0.63s` (P1 met).
- Step 2 COMLab (`tests registry`): `931 passed, 5 skipped in 12.12s` (P2 met).
- Step 2 wired (`apps/wired/tests`): `195 passed in 10.52s` (P2 met).
- Step 2 UI (`apps/ui`): `80 passed in 7.31s` (P2 met).
- `git checkout -- labs/comlab/registry/docs/case_library.html`: restored CRLF-rewritten tracked file.
- Step 3 ruff (`ruff.exe check --no-cache` on the 5 touched `.py` files): `All checks passed!`.
- Step 3 `decel_co` counts: `ingestion.py:1`, `integration_shim.py:0`, `composition.py:0`, `load_corpus.py:0` (P3 met).

## CODE REVIEW
- **Scope (PASS):** Only the 5 code/test files in `### Files to touch ###` (plus this progress note and `RESULT_T-AUD-205.md`) were modified/created. Out-of-scope files (`apps/ui`, v7 corpus CSV, `test_t_aud_203_decel_co_not_cat.py`) were untouched.
- **Contracts (PASS):** `GasLabPayload` no longer declares `decel_co_pct` and retains default pydantic extra-ignore behavior, so callers sending `decel_co_pct` remain valid and do not mirror it into `model_dump()`.
- **Boundaries & Provenance (PASS):** No cross-lab imports introduced; R1-R5 match the task specification verbatim.
- **Tests (PASS):** `test_t_aud_205_decel_co_not_mirrored.py` verifies both `model_fields` exclusion and extra-input tolerance; all three suites pass with 0 failures.

## Time
| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-07T17:40:47Z | 2026-12-07T17:41:56Z | 1.1 | ABSENT |
