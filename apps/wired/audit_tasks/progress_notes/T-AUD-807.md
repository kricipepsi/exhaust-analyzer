# T-AUD-807 — Progress Note

- **Task file:** `apps/wired/audit_tasks/T-AUD-807_logic_fix_gas_invalid_reading_high_807(2).md`
- **Correction in force:** `apps/wired/audit_tasks/corrections/T-AUD-807_correction_1.md` (2026-12-14)
- **Prior blocker record (left unchanged):** `apps/wired/audit_tasks/progress_notes/T-AUD-807.blocker.json`
- **Branch:** `agy/T-AUD-807` (worktree; Cowork promotes into `audit-T-AUD-fixes-20261211`)
- **BASE:** `18b6fb69`

## Baseline (BASE `18b6fb69`)

- `git status --porcelain`: empty (clean tree)
- `git branch --show-current`: `agy/T-AUD-807`
- `git rev-parse --short HEAD`: `18b6fb69`
- Preconditions (`process.py`, `validity_gates.py`, `resolution.py`, `D5.py`): `checked` (all 4 present)
- Step 1 (gaslab targeted test): `no tests ran in 0.18s` (exit 4 — file does not exist)
- Step 2 (gaslab full suite): `334 passed, 1 skipped, 4 deselected in 14.21s` (exit 0)
- Step 3 (wired full suite): `282 passed in 34.66s` (exit 0)

## Readiness challenge

- (a) Starting state matches task: `BASE 18b6fb69` on `agy/T-AUD-807` (expected per `.go.txt`), clean `git status`, all 4 precondition files exist, and baseline steps 1-3 match (`no tests ran`, `334 passed, 1 skipped, 4 deselected`, `282 passed`).
- (b) Test fails for intended reason: before R1, `process()` passes unvalidated `context.reading_high` directly to `classify()` and copies it into `high_idle_*`; thus R4(a) fails because `high_idle_*` fields are populated instead of `None`, and R4(c) fails because `chemical_state` becomes `VVT_FAILURE` instead of matching `process(idle, reading_high=None)` (`WORN_VALVE_SEALS`). Verified in red-gate run below.
- (c) Independently derived decisive expected value compared with test:
  - Idle `GasReading(hc=350, co=0.2, co2=14.5, o2=0.2, nox=30)`: `co+co2+o2 = 14.9` in `[14.0, 17.5]` and `co+co2 = 14.7 > 6.0` -> `SampleValidity.VALID`.
  - R4(a) diluted high `GasReading(hc=8, co=0.01, co2=4.5, o2=0.05, nox=5)`: `co+co2+o2 = 4.56 < 14.0` -> `triangle_gate` returns `INVALID` -> `sample_validity` returns `INVALID` -> dropped to `None`, so all six `high_idle_*` are `None` and `chemical_state == process(idle, reading_high=None).chemical_state` (`WORN_VALVE_SEALS`).
  - R4(b) valid high `GasReading(hc=20, co=0.1, co2=14.8, o2=0.1, nox=30)`: `co+co2+o2 = 15.0` in `[14.0, 17.5]` and `co+co2 = 14.9 > 6.0` -> `VALID` -> kept, `chemical_state == WORN_VALVE_SEALS` and `high_idle_hc == 20`.
  - R4(c) diluted high `GasReading(hc=10, co=0.02, co2=5.0, o2=0.1, nox=10)`: `co+co2+o2 = 5.12 < 14.0` -> `INVALID` -> dropped to `None`, so `chemical_state == process(idle, reading_high=None).chemical_state` (`WORN_VALVE_SEALS`) instead of `VVT_FAILURE`.
- (d) No contradiction or missing decision prevents implementation: correction 01 resolved B63 cleanly; R1-R4 are self-consistent and require no `resolution.py` edit.
- (e) Teach-back: `gaslab.process.process()` will screen `context.reading_high` through `sample_validity()` before classification, dropping it to `None` with a `logger.warning` when `SampleValidity.INVALID` so neither `classify()` nor the six `high_idle_*` payload fields consume a diluted high-idle reading. The decisive check is `tests/unit/test_t_aud_673_d5_invalid_reading_high.py` (3 tests: invalid diluted high-idle drops all six `high_idle_*` to `None` and matches `reading_high=None`, valid high-idle preserves `WORN_VALVE_SEALS` and `high_idle_hc == 20`, and the second invalid diluted high-idle no longer flips `chemical_state` to `VVT_FAILURE`) alongside full gaslab (`337 passed, 1 skipped, 4 deselected`) and wired (`282 passed`) suites.

## Assumptions worked past

- `process.py` has no existing logger; per R2 ("One `logger.warning` (or the module's existing logger)"), added standard module logger `logger = logging.getLogger(__name__)`.
- Only `SampleValidity.INVALID` drops `reading_high` (per R1); `SampleValidity.EXTERNAL_O2_SUSPECT` and `SampleValidity.VALID` pass through unchanged.
- Signature unchanged: `process(reading: GasReading, context: GasLabContext) -> GasLabPayload`, no new payload field, no new exception raised.
- Approach chosen: filter `reading_high` in `process()` before `classify()` and reuse the local `reading_high` variable for `high_idle_*` population. Rejected: filtering inside `resolution.py` (forbidden by R3) or returning `INVALID` for the whole payload (forbidden by R1).

## Red gate

Ran `tests/unit/test_t_aud_673_d5_invalid_reading_high.py` against unmodified `labs/gaslab/gaslab/process.py` (`BASE 18b6fb69`):
- `2 failed, 1 passed in 0.71s`
- `test_invalid_diluted_reading_high_is_dropped_and_high_idle_fields_none`: FAILED (`AssertionError: assert 8 is None` on `payload.high_idle_hc`)
- `test_valid_reading_high_is_preserved_for_classification_and_payload`: PASSED
- `test_invalid_diluted_reading_high_cannot_flip_chemical_state_to_vvt_failure`: FAILED (`AssertionError: assert VVT_FAILURE == WORN_VALVE_SEALS`)

## VERIFICATION GATE

Verdict: **CLEAN**

| Gate | Command | Result |
|---|---|---|
| Compile | `C:/4DApp/.venv/Scripts/python.exe -m py_compile labs/gaslab/gaslab/process.py labs/gaslab/tests/unit/test_t_aud_673_d5_invalid_reading_high.py` | PASS (exit 0) |
| Ruff lint | `py -m ruff check labs/gaslab/gaslab/process.py labs/gaslab/tests/unit/test_t_aud_673_d5_invalid_reading_high.py` | PASS (`All checks passed!`, exit 0) |
| Ruff security | `py -m ruff check --select S labs/gaslab/gaslab/process.py` | PASS (`All checks passed!`, exit 0) |
| Pyright | `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe labs/gaslab/gaslab/process.py labs/gaslab/tests/unit/test_t_aud_673_d5_invalid_reading_high.py` | PASS (`0 errors, 0 warnings, 0 informations`, exit 0) |
| Step 1 (targeted unit test) | `(cd labs/gaslab && PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q tests/unit/test_t_aud_673_d5_invalid_reading_high.py)` | PASS (`3 passed in 0.62s`, exit 0) |
| Step 2 (gaslab full suite) | `(cd labs/gaslab && PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q)` | PASS (`337 passed, 1 skipped, 4 deselected in 14.52s`, exit 0) |
| Step 3 (wired full suite) | `(cd apps/wired && PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q)` | PASS (`282 passed in 36.37s`, exit 0) |
| Step 4 (git status / diff) | `git diff 18b6fb69 --stat` and `git status --porcelain` | PASS (only paths in `### Files to touch ###` modified/created; prior `.blocker.json` untouched) |

## CODE REVIEW

Verdict: **CLEAN**

1. **Scope (BLOCKING):** PASS. Only `labs/gaslab/gaslab/process.py` (`process` function + imports/logger) and new test `labs/gaslab/tests/unit/test_t_aud_673_d5_invalid_reading_high.py` touched. `resolution.py`, probes, claim registers, and `T-AUD-807.blocker.json` untouched.
2. **Contracts (BLOCKING):** PASS. No new payload fields added (R2); `GasLabPayload` contract unchanged; dropped `reading_high` yields `None` across all six `high_idle_*` fields (R1).
3. **Provenance (BLOCKING):** PASS. No new numeric literals introduced; delegates validity check to `gaslab.validity_gates.sample_validity`.
4. **Boundaries (BLOCKING):** PASS. No cross-lab imports; `process.py` imports only within `gaslab`.
5. **Tests:** PASS. 3 offline unit tests covering R4(a), R4(b), R4(c) plus R2 warning log; red gate verified R4 mutant failures on `high_idle_hc` and `chemical_state`.
6. **Structural craft (WARNING):** PASS. Minimal diff (+23/-9 lines in `process.py`), standard `logging.getLogger(__name__)`, zero ruff/pyright warnings.

## Time

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-14T13:52:18Z | 2026-12-14T13:55:09Z | 2.9 | ABSENT |

