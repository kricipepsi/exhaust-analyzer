# Result

## Status
completed

## Summary
SF-003 split per R1-R3: SF-003 is now stuck rich (GATING `o2_voltage gt 0.85`, DTCs P0132/P0134, passes_cases `case_026`); new SF-009 is stuck lean (GATING `o2_voltage lt 0.2`, DTCs P0131/P0134, passes_cases `case_025`), appended last in `sensor_fault.json`, every other field copied from SF-003. Count pins restated (9 SF rules, 85 router rules, 19 distinct passes_cases, 16 delta gates); two consumer comments name SF-009. The new runtime test goes from `2 failed, 3 passed` (base) to `5 passed`.

## Files changed
Commit `29a39b0` (7 files): `labs/comlab/registry/rules/sensor_fault.json`, `labs/comlab/registry/tests/test_t_aud_105_o2_gate_runtime.py` (new), `labs/comlab/registry/tests/test_sensor_fault_rules.py`, `labs/comlab/registry/tests/test_integration_shim.py`, `labs/comlab/tests/unit/test_t_aud_24k_sf_perception_delta.py`, `apps/wired/wired/composition.py` (comment), `labs/comlab/comlab/schemas/ingestion.py` (comment).
Docs commit: `apps/wired/audit_tasks/progress_notes/T-AUD-105.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-105.md`.
Runtime (outside clone): `C:/4DApp/recheck/T-AUD-105/after.json` (rewritten by step 3).

## Commands executed
- First action and Preconditions (verbatim) → `fix/T-AUD-105`, empty porcelain, `rehearsal`; `checked`, no MISSING.
- Base red run: `cd labs/comlab && $PY -m pytest -p no:cacheprovider -q --rootdir=. C:/4DApp/recheck/T-AUD-105/test_t_aud_105_o2_gate_runtime.py` → `2 failed, 3 passed`.
- `$PY -I C:/4DApp/recheck/T-AUD-105/split_sf003.py labs/comlab/registry/rules/sensor_fault.json` → `ok`.
- `cp C:/4DApp/recheck/T-AUD-105/test_t_aud_105_o2_gate_runtime.py labs/comlab/registry/tests/`.
- `git apply --exclude=labs/comlab/registry/rules/sensor_fault.json C:/4DApp/recheck/T-AUD-105/rehearsal.patch`.
- `py -m ruff check <6 .py files>`; `py -m ruff check --select S <new test>`.
- Verification steps 1-4 verbatim; `cmp` of the new test.
- `git add <7 paths>`; `git -c user.name=Claude -c user.email=noreply@anthropic.com commit -m "fix(T-AUD-105): …"`.

## Validation evidence
- Step 1: `515 passed, 5 skipped in 2.17s`; `614 passed in 11.00s`; `case_library.html` restored.
- Step 2: `193 passed in 8.23s`; `401 passed, 2 skipped in 1.01s`.
- Step 3: `changed 0 of 314` / `family accuracy 224 of 314 (before 224)` / `gained 0 lost 0`.
- Step 4: no output (the full `diff` against `rehearsal.patch` is empty too). `cmp`: no output, rc 0.
- Previous decisive failure absent: `test_o2_gate_boundary[SF-003-0.86-0.85]` and `[SF-009-0.19-0.2]` now pass (`5 passed in 0.33s`).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | steps 1-3 output above equals P2 |
| 2 | MET | step 4 prints nothing; `cmp` prints nothing |
| 3 | MET | `29a39b0` on `fix/T-AUD-105` holds the R4 files (7 code paths; see Decisions); `git status --porcelain` empty after the docs commit |

## Decisions the task did not specify
- The five hand edits of R4 were applied from `rehearsal.patch` with `git apply` (excluding the JSON, which the split script wrote), since the task requires the diff to equal that patch. Line ends unchanged (`i/lf w/lf`).
- "Eight files of R4": R4 names seven code paths. All seven are in `29a39b0`; the note and RESULT went in a separate `docs(T-AUD-105)` commit, as T-AUD-61 did (e9ae900), so the porcelain is empty at the end. Recorded as SOFT in the note.

## Pre-existing changes preserved
none: the porcelain was empty at the start.

## Rollback
On `fix/T-AUD-105` only: `git -C C:/4DApp/repo revert HEAD 29a39b0` (docs commit, then the fix commit). The branch is not pushed.

## Remaining risks or uncertainties
- The corpus has no case whose freeze-frame O2 reading reaches these gates (task Context), so the split is exercised only by the new runtime test, not by the corpus.
- v1 ERR-SF texts and the KG still describe one rule (row T-AUD-106, out of scope).

## Branch and log
```
$ git -C C:/4DApp/repo branch --show-current
fix/T-AUD-105
$ git -C C:/4DApp/repo log --oneline fix/T-AUD-104..HEAD
<docs(T-AUD-105) commit: HEAD, the commit that holds this file>
29a39b0 fix(T-AUD-105): split SF-003 into stuck rich (SF-003, o2 > 0.85 V) and stuck lean (SF-009, o2 < 0.20 V); re-state pins
055e991 T-AUD-105: SF-003 split spec (rehearsed)
```
