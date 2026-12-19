# Result

## Status
completed

## Summary
Promoted the `co2 lt 5.0` OBD evidence row from `SUGGESTIVE` to `GATING` in `NS-001` and `NS-002` (`labs/comlab/registry/rules/non_starter.json`), re-pinned `test_ns001_co2_gating` in `labs/comlab/registry/tests/test_non_starter_rules.py`, and added the 6-case regression test `labs/comlab/registry/tests/test_t_aud_927_ns_co2_gating.py`. Running-engine misfires (`rpm=800, co2=12.0 %`, probe D9) no longer fire `NS-001` or `NS-002` (`NOREPRO D9`), while cranking no-start (`rpm=250, co2=3.0 %`) and REAL-003 (`rpm=800, co2=1.16 %`) continue to fire.

v7 accuracy suite (R4):
- Before (`BASE 00a1f447`): `Accuracy Cases: 120/274 passed (43.80%)`
- After: `Accuracy Cases: 120/274 passed (43.80%)`

Time:
| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-19T10:50:31Z | 2026-12-19T10:55:56Z | 5.4 | ABSENT |

## Files changed
- `labs/comlab/registry/rules/non_starter.json` (MODIFIED: R1 — changed `"tier": "SUGGESTIVE"` to `"tier": "GATING"` on `co2 lt 5.0` in `NS-001` and `NS-002` only)
- `labs/comlab/registry/tests/test_non_starter_rules.py` (MODIFIED: R2 — renamed `test_ns001_co2_suggestive` to `test_ns001_co2_gating` with `EvidenceTier.GATING`, updated docstring and assertion message)
- `labs/comlab/registry/tests/test_t_aud_927_ns_co2_gating.py` (CREATED: R3 — 6 parametrized cases over `NS-001`/`NS-002` for (a) `rpm=800, co2=12.0`, (b) `rpm=250, co2=3.0`, (c) `rpm=800, co2=1.16`)
- `apps/wired/audit_tasks/progress_notes/T-AUD-927.md` (CREATED: readiness challenge, BASE outputs, red gate, `VERIFICATION GATE`, `CODE REVIEW`, `## Time`)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-927.md` (CREATED: this file)
- `labs/comlab/registry/docs/case_library.html` (runtime write by comlab suite; restored via `git restore`)

## Commands executed
All Python/pytest commands ran with `PYTHONPATH=$PWD\labs\comlab;$PWD\apps\wired`, `PYTHONDONTWRITEBYTECODE=1`, and `C:/4DApp/.venv/Scripts/python.exe` (verified `registry.__file__` and `wired.__file__` resolve inside `C:\4DApp\.agy\T-AUD-927`).
1. First action, preconditions, and import check (`git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD`, GATING count, precondition paths, `import registry, wired`).
2. BASE verification steps 3–6 (`labs/comlab` pytest + `git restore case_library.html`, `apps/wired` pytest, `D9.py`, `v7/run_suite.py`).
3. Red gate on BASE: `pytest -p no:cacheprovider -v registry/tests/test_t_aud_927_ns_co2_gating.py`.
4. Static checks and diff review: `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`, `git diff`.
5. Final verification steps 1–6 and clock delta computation.
6. Final verification step 7 (`git status --porcelain`).

## Validation evidence
- **Red gate on BASE (`00a1f447`):** `2 failed, 4 passed in 0.59s` — both case (a) (`test_running_misfire_high_co2_blocked`) failed with `AssertionError: assert 0.8 is None`; all 4 of cases (b) and (c) passed.
- **Step 1 (`GATING` count in `non_starter.json`):** BASE `6` -> After `8` (`G0 + 2`).
- **Step 2 (targeted pytest `test_t_aud_927_ns_co2_gating.py` + `test_non_starter_rules.py`):** `37 passed in 0.59s`.
- **Step 3 (full `labs/comlab` pytest + `git restore case_library.html`):** BASE `1351 passed, 5 skipped in 12.71s` -> After `1357 passed, 5 skipped in 11.38s` (`+6`, 0 failed, 0 errors).
- **Step 4 (full `apps/wired` pytest):** BASE `342 passed in 76.79s (0:01:16)` -> After `342 passed in 75.64s (0:01:15)` (equal, 0 failed, 0 errors).
- **Step 5 (probe `D9.py`):** BASE `REPRO D9 rpm 800 co2 12 -> NS-001 0.8, NS-002 0.8 ...` -> After `NOREPRO D9`.
- **Step 6 (`v7/run_suite.py`):** BASE `Accuracy Cases: 120/274 passed (43.80%)` -> After `Accuracy Cases: 120/274 passed (43.80%)`.
- **Static checks:** `py_compile` exit 0; `ruff check` `All checks passed!`; `ruff check --select S` only `S101` (`assert` in pytest tests); `pyright` 0 errors on `test_t_aud_927_ns_co2_gating.py` (1 pre-existing error on untouched line 429 of `test_non_starter_rules.py`).

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Every Verification step 1–7 printed its expected after-state (`8`; `37 passed`; `1357 passed, 5 skipped`; `342 passed`; `NOREPRO D9`; `Accuracy Cases: 120/274 passed (43.80%)`; `git status --porcelain` shows only task write-scope paths). |
| 2 | MET | On BASE (`00a1f447`), `pytest -p no:cacheprovider -v registry/tests/test_t_aud_927_ns_co2_gating.py` returned `2 failed, 4 passed`: both case (a) tests failed (`assert 0.8 is None`), and all 4 of (b) and (c) passed. |
| 3 | MET | Only paths in `### Files to touch ###` were modified/created (`non_starter.json`, `test_non_starter_rules.py`, `test_t_aud_927_ns_co2_gating.py`, `T-AUD-927.md`, `RESULT_T-AUD-927.md`), with `case_library.html` restored via `git restore`. No git commit run per agy lane rules (Cowork commits on promotion). |

## Decisions the task did not specify
none

## Pre-existing changes preserved
None (`git status --porcelain` was clean at start).

## Rollback
`git restore labs/comlab/registry/rules/non_starter.json labs/comlab/registry/tests/test_non_starter_rules.py` and remove the three created files (`labs/comlab/registry/tests/test_t_aud_927_ns_co2_gating.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-927.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-927.md`).

## Remaining risks or uncertainties
None. Pre-existing pyright error on untouched line 429 of `labs/comlab/registry/tests/test_non_starter_rules.py` (`reportOperatorIssue` on `float | None > float | None`) was left untouched per R2 ("No other test in the file changes").
