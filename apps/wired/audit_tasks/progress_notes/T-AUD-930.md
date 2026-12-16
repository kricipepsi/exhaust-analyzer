# T-AUD-930 progress note

## Baseline

Command:
```powershell
(Get-Date).ToUniversalTime().ToString("yyyy-MM-ddTHH:mm:ssZ")
git status --porcelain
git branch --show-current
git rev-parse --short HEAD
Test-Path labs/gaslab/gaslab/ranking.py
```
- Start UTC: `2026-12-16T22:39:01Z`
- `git status --porcelain`: empty
- Branch: `agy/T-AUD-930` (expected per `T-AUD-930.go.txt` lane rule)
- `BASE`: `0541d451`
- Precondition `labs/gaslab/gaslab/ranking.py`: `True`
- `gaslab.__file__` with `PYTHONPATH=$PWD\labs\gaslab`: `C:\4DApp\.agy\T-AUD-930\labs\gaslab\gaslab\__init__.py`
- Verification step 1 on `BASE`:
  `599 passed, 1 skipped, 4 deselected in 23.19s`
- Base probe on D3 reading (`hc=250, co=0.05, co2=11.0, o2=5.0, nox=100`, D3 DNA):
  - `classify(...)` -> `(ChemicalSignature.LEAN_MISFIRE, SampleValidity.VALID)`
  - `rank_candidates(...)` -> `[('LEAN_MIXTURE', 'SPECIFIC', 0.833521, (False, 76.59251828631139)), ('LEAN_MISFIRE', 'SPECIFIC', 0.833517, (False, 74.32894461859979))]`

## Readiness

- (a) Starting state matches task: clean `git status`, expected worktree branch `agy/T-AUD-930`, `BASE` `0541d451`, `labs/gaslab/gaslab/ranking.py` present, baseline gaslab suite `599 passed, 1 skipped, 4 deselected`.
- (b) Test fails for intended reason: on `BASE`, for the D3 reading (`hc=250, co=0.05, co2=11.0, o2=5.0, nox=100`, D3 DNA), `classify()` returns `LEAN_MISFIRE`, whereas `rank_candidates()` returns `LEAN_MIXTURE` first because `ranking.py:275` re-sorts `ranked` by `_sort_key` (`-raw_score` from raw-width `_specificity`).
- (c) Independently derived decisive expected value: `classify()` orders candidates by `_candidate_rank(name, faults) = (_is_catch_all(faults[name]), _ranking_specificity(name, faults))`. On the D3 reading, `_candidate_rank("LEAN_MISFIRE", faults) = (False, 74.32894461859979)` < `_candidate_rank("LEAN_MIXTURE", faults) = (False, 76.59251828631139)`, so returning `ranked` in `_candidate_rank` order puts `LEAN_MISFIRE` at index 0 (`rank_candidates(...)[0].signature == ChemicalSignature.LEAN_MISFIRE == classify(...)[0]`) while keeping `CATCH_ALL` last and preserving `raw_score` and `specificity_inverse`.
- (d) No contradiction or missing decision prevents implementation: `ranking.py` already builds `ranked` in `_candidate_rank` order, `_sort_key` has no external callers, and `test_rank_candidates.py:143-150` is authorised for R3 re-pinning.
- (e) Teach-back: remove the `_sort_key` re-sort (and unused `_sort_key`) in `rank_candidates()` so it returns `ranked` in `_candidate_rank` order without altering `_raw_score` or `_specificity`, add `test_t_aud_930_rank_follows_classify.py`, and re-pin `test_rank_candidates.py` under R3. Decisive check: the new D3 test fails on `BASE` with `LEAN_MIXTURE` ahead of `LEAN_MISFIRE`, passes after the fix, and the full gaslab suite passes with `599 + N` passed, 1 skipped, 4 deselected.

## Assumptions worked past

- Per `T-AUD-930.go.txt` lane rules, this run executes in the `agy/T-AUD-930` worktree without running `git commit`/`git switch`/`git checkout`, so the R3 re-pin is left in the working tree for Cowork promotion rather than placed in a separate git commit by this agent; it is recorded clearly as a soft SCOPE finding below and in `RESULT_T-AUD-930.md`.
- Removing `_sort_key` in `labs/gaslab/gaslab/ranking.py` is explicitly authorised in `### Files to touch ###` ("and `_sort_key` if it becomes unused"); grep confirmed no other references in `labs/gaslab`.

## Red gate (BASE, before the R1 edit)

`pytest -p no:cacheprovider -q tests/unit/test_t_aud_930_rank_follows_classify.py` -> `2 failed in 0.53s`:
- `FAILED tests/unit/test_t_aud_930_rank_follows_classify.py::test_d3_rank_candidates_first_is_lean_misfire_and_matches_classify`
  `AssertionError: assert <ChemicalSignature.LEAN_MIXTURE: 'LEAN_MIXTURE'> == <ChemicalSignature.LEAN_MISFIRE: 'LEAN_MISFIRE'>`
- `FAILED tests/unit/test_t_aud_930_rank_follows_classify.py::test_d3_rank_candidates_follows_candidate_rank_order`
  `AssertionError: At index 0 diff: <ChemicalSignature.LEAN_MIXTURE: 'LEAN_MIXTURE'> != <ChemicalSignature.LEAN_MISFIRE: 'LEAN_MISFIRE'>`

The mutant (restoring `sorted(ranked, key=_sort_key)`) is this exact `BASE` run, which fails both tests.

## Implementation

- **R1 (`labs/gaslab/gaslab/ranking.py`)**: Returned `ranked` directly in `rank_candidates()` (preserving the `_candidate_rank` order with catch-all last), removed the now-unused `_sort_key` helper, and updated `rank_candidates()`'s one-line docstring. Left `_raw_score`, `_specificity`, `raw_score`, and `specificity_inverse` untouched.
- **R2 (`labs/gaslab/tests/unit/test_t_aud_930_rank_follows_classify.py`)**: Added 2 unit tests:
  1. `test_d3_rank_candidates_first_is_lean_misfire_and_matches_classify` (decisive case on the D3 reading & D3 DNA, also checking both `LEAN_MISFIRE` and `LEAN_MIXTURE` are present and `raw_score`/`specificity_inverse` remain populated).
  2. `test_d3_rank_candidates_follows_candidate_rank_order` (guard checking `_candidate_rank` order).
- **R3 (`labs/gaslab/tests/unit/test_rank_candidates.py`)** — **soft SCOPE finding**: Re-pinned `test_ordering_deterministic` (lines 134-150) from the raw-score sort key `(-candidate.raw_score, -candidate.specificity_inverse, candidate.signature.value)` to `_candidate_rank(candidate.signature.value, faults)` as explicitly directed by R1/R3. No other existing test in `labs/gaslab` failed (`601 passed, 1 skipped, 4 deselected`).

## VERIFICATION GATE

- Step 1 (`labs/gaslab` pytest suite): `601 passed, 1 skipped, 4 deselected` (BASE: `599 passed, 1 skipped, 4 deselected`; delta `+2 passed` from the 2 new tests in `test_t_aud_930_rank_follows_classify.py`; `0 failed`, `0 error`).
- Step 2 (`git status --porcelain`): shows only this row's 5 authorised paths (Cowork commits on promotion; no `git commit` run per `T-AUD-930.go.txt`).
- Static checks on all 3 touched `.py` files:
  - `py_compile`: PASS (exit 0)
  - `py -m ruff check`: `All checks passed!`
  - `py -m ruff check --select S labs/gaslab/gaslab/ranking.py`: `All checks passed!` (test files have standard `S101` `assert` only)
  - `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`: `0 errors, 0 warnings, 0 informations`
- Verdict: `CLEAN`

## CODE REVIEW

- **Scope**: `git diff --stat` touches only `labs/gaslab/gaslab/ranking.py` (+2/-15) and the R3 re-pin `labs/gaslab/tests/unit/test_rank_candidates.py` (+4/-7), plus the new test `test_t_aud_930_rank_follows_classify.py`, this note, and `RESULT_T-AUD-930.md`. Soft SCOPE finding: R3 re-pin of `test_rank_candidates.py::test_ordering_deterministic` (explicitly directed by R1). CLEAN.
- **Contracts**: No JSON boundary, schema, or reported field changed; `raw_score` and `specificity_inverse` are preserved unchanged. CLEAN.
- **Provenance**: No new domain numeric literals added. CLEAN.
- **Boundaries**: No cross-lab imports; `ranking.py` remains isolated within `gaslab`. CLEAN.
- **Anti-orphan**: Removed unused `_sort_key`; no new unreferenced production symbols introduced. CLEAN.
- **Tests**: No network; decisive test failed on `BASE` for the exact R1 reason and passes after the fix. CLEAN.

## Time

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| precheck + implement + verify | 2026-12-16T22:39:01Z | 2026-12-16T22:41:49Z | 2.8 | ABSENT |
