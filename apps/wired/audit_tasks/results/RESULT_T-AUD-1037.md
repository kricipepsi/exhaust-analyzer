# Result

## Status
completed

## Summary
Updated `OV-002` in `labs/comlab/registry/rules/overheating.json` to gate on the over-temperature DTC `P0217` instead of `P0128` (R1), updated case `NEW-overheating-02` across `corpus_curated.csv`, `corpus_meta.json`, and `case_library/overheating.md` while keeping the `overheating_thermostat_p0128` id (R2), re-pinned `test_overheating_rules.py::test_ov002_p0217_gating`, and added `test_t_aud_1037_ov002_p0217.py` (R3).

v7 accuracy comparison (R4):
- Before (`BASE` `21208044`): `Accuracy Cases: 120/274 passed (43.80%)`
- After: `Accuracy Cases: 120/274 passed (43.80%)`

Time:

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-19T07:56:26Z | 2026-12-19T07:59:19Z | 2.9 | ABSENT |

## Files changed
- `labs/comlab/registry/rules/overheating.json` (MODIFIED: R1 — `OV-002` GATING `dtc_codes` `["P0128"]` -> `["P0217"]` and `description` updated)
- `labs/comlab/registry/corpus_curated.csv` (MODIFIED: R2 — `NEW-overheating-02` `dtcs`, `description`, and `reasoning` updated; `overheating_thermostat_p0128` id preserved)
- `labs/comlab/registry/corpus_meta.json` (MODIFIED: R2 — `NEW-overheating-02` `dtcs` and `notes` updated)
- `labs/comlab/registry/graph/v2_docs/ingest_ready/case_library/overheating.md` (MODIFIED: R2 — `NEW-overheating-02` `Description`, `DTCs`, and `Reasoning` updated)
- `labs/comlab/registry/tests/test_overheating_rules.py` (MODIFIED: R3 — `test_ov002_p0128_gating` re-pinned as `test_ov002_p0217_gating`)
- `labs/comlab/registry/tests/test_t_aud_1037_ov002_p0217.py` (CREATED: R3 — decisive `(a)` `P0128` excluded and guard `(b)` `P0217` included)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1037.md` (CREATED: baseline, readiness challenge, verification gate, code review, time)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1037.md` (CREATED: this file)

## Commands executed
- Baseline & preconditions: `git status --porcelain`, `git branch --show-current` (`agy/T-AUD-1037`), `git rev-parse --short HEAD` (`21208044`), `P0128` count (`2`), precondition file check (`checked`), `PYTHONPATH` import check (`registry` and `wired` resolved inside `C:\4DApp\.agy\T-AUD-1037`).
- BASE Verification steps 1, 3, and 4 (`overheating.json` counts, `labs/comlab` pytest + `git restore labs/comlab/registry/docs/case_library.html`, `apps/wired/v7/run_suite.py`).
- Red gate on `BASE`: `pytest -p no:cacheprovider -v registry/tests/test_t_aud_1037_ov002_p0217.py`.
- Inner loop: JSON parse check (`overheating.json`, `corpus_meta.json`), `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`.
- After Verification steps 1–5 (using `PY=C:/4DApp/.venv/Scripts/python.exe`, `PYTHONDONTWRITEBYTECODE=1`, `PYTHONPATH="$PWD\labs\comlab;$PWD\apps\wired"`, `git restore labs/comlab/registry/docs/case_library.html`).

## Validation evidence
- **Red gate on `BASE` (`21208044`):**
  - `test_ov002_does_not_score_with_p0128`: `FAILED` (`AssertionError: assert 'OV-002' not in {'OV-002'}`)
  - `test_ov002_scores_with_p0217`: `FAILED` (`AssertionError: assert 'OV-002' in set()`)
  - Summary: `2 failed in 0.47s`
- **Step 1 (`overheating.json` counts):** BASE `P0128: 2`, `P0217: 0` -> After `P0128: 0`, `P0217: 2`
- **Step 2 (NEW + overheating tests):** `35 passed in 0.49s` (exit 0)
- **Step 3 (`labs/comlab` pytest):** BASE `1339 passed, 5 skipped in 9.12s` -> After `1341 passed, 5 skipped in 9.75s` (exit 0; `labs/comlab/registry/docs/case_library.html` restored via `git restore`)
- **Step 4 (`apps/wired/v7/run_suite.py`):** BASE `Accuracy Cases: 120/274 passed (43.80%)` -> After `Accuracy Cases: 120/274 passed (43.80%)` (exit 0)
- **Step 5 (`git status --porcelain`):** Only the 8 write-scope files (uncommitted per lane rule; Cowork commits on promote).
- **Static checks on touched files:** JSON parse `JSON_OK`; `py_compile` exit 0; `ruff check` `All checks passed!` (exit 0); `ruff check --select S` only `S101` (`assert` in pytest); `pyright` `0 errors, 0 warnings, 0 informations` (exit 0).

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Every Verification step prints the expected after-state: Step 1 `P0128: 0` then `P0217: 2`; Step 2 `35 passed in 0.49s`; Step 3 `1341 passed, 5 skipped in 9.75s` (BASE `1339` + 2 NEW, 0 failed/error); Step 4 `Accuracy Cases: 120/274 passed (43.80%)` unchanged; Step 5 only the 8 write-scope files (no commits per lane rule). |
| 2 | MET | On `BASE` `21208044`, NEW (a) `test_ov002_does_not_score_with_p0128` failed (`AssertionError: assert 'OV-002' not in {'OV-002'}`) and NEW (b) `test_ov002_scores_with_p0217` failed (`AssertionError: assert 'OV-002' in set()`): `2 failed in 0.47s`. |
| 3 | MET | Only the paths named in `### Files to touch ###` were modified or created (uncommitted in worktree `agy/T-AUD-1037` per lane rules; Cowork commits on promote). |

## Decisions the task did not specify
- Followed `T-AUD-1037.go.txt` lane overrides: did not run `git commit`/`git push`/`git switch`/`git checkout`, used `git restore` for `labs/comlab/registry/docs/case_library.html`, and omitted the git branch/log paste here.

## Pre-existing changes preserved
None (`git status --porcelain` was clean on `BASE` `21208044`).

## Rollback
Restore modified files with `git restore labs/comlab/registry/rules/overheating.json labs/comlab/registry/corpus_curated.csv labs/comlab/registry/corpus_meta.json labs/comlab/registry/graph/v2_docs/ingest_ready/case_library/overheating.md labs/comlab/registry/tests/test_overheating_rules.py` and remove the 3 created files (`labs/comlab/registry/tests/test_t_aud_1037_ov002_p0217.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-1037.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-1037.md`).

## Remaining risks or uncertainties
None. `EF-003` (`ecu_fault.json`) retains `P0128` as required; generated graph/history files and audit registers are untouched per `### Out of scope ###`.
