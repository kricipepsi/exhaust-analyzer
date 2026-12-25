# Result

## Status
completed

## Summary
Removed LC-006's idle NOx `>= 1000.0 ppm` gating row so a stored `P0401` fires `LC-006` regardless of idle NOx, updated its description, `source_wiki_refs`, and matching `integration_shim.py` comment, replaced the obsolete R3b test with the verbatim R3a test, and resynced/repaired the `comlab-code` register and facts CSVs.

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | `2026-12-25T07:27:05Z` | `2026-12-25T07:29:32Z` | `2.5` | ABSENT |

## Files changed
- `labs/comlab/registry/rules/lean_condition.json` (MODIFIED: R2a text edits only; LC-006 `obd_evidence` -> `[]`, removed `"GAS_VOCABULARY \u00a710.5"` from `source_wiki_refs`, updated `description`)
- `labs/comlab/registry/integration_shim.py` (MODIFIED: R2b comment line 1318)
- `labs/comlab/registry/tests/test_t_aud_1143_p0401_without_nox_gate.py` (CREATED: R3a verbatim copy from `C:/4DApp/recheck/scratch/sim1143/test_t_aud_1143_p0401_without_nox_gate.py`)
- `labs/comlab/registry/tests/test_t_aud_1114_egr_flow_code.py` (MODIFIED: R3b deleted `test_p0401_without_high_nox_is_not` and its parametrize decorator)
- `apps/wired/audit_tasks/codeaudit/candidates_comlab.csv` (MODIFIED: Verification step 5)
- `apps/wired/audit_tasks/codeaudit/claims_comlab.csv` (MODIFIED: Verification steps 5-6)
- `apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` (MODIFIED: Verification steps 5-6)
- `labs/gaslab/audit_tasks/wikiaudit/FACTS.csv` (MODIFIED: Verification step 6)
- `labs/gaslab/audit_tasks/wikiaudit/FACT_MEMBERS.csv` (MODIFIED: Verification step 6)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1143.md` (CREATED)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1143.md` (CREATED)

## Commands executed
- `git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD`, `git rev-parse HEAD`
- Precondition `Test-Path` checks for all 7 required paths
- `C:/4DApp/.venv/Scripts/python.exe -c "import registry; print(registry.__file__)"`
- Copy R3a test verbatim and run pytest on `BASE` (`83516af7`)
- Verification steps 1, 2 (with `git restore labs/comlab/registry/docs/case_library.html`), 3, 4, 5, 6, 7, 8, and 9 using `C:/4DApp/.venv/Scripts/python.exe`, `PYTHONDONTWRITEBYTECODE=1`, `pytest -p no:cacheprovider`, and worktree `PYTHONPATH`
- P6 check (`Select-String '"value": 1000.0'` on `lean_condition.json`) and `git diff` review
- Clock reads and Python elapsed-minute computation

## Validation evidence
- Step 1 (before): `3 failed, 2 passed in 0.44s` (NEW cases `13.2`, `15.0`, `999.0` failed with `AssertionError: assert '__NONE__' == 'LC-006'`; 2 PIN passed)
- Step 1 (after): `5 passed in 0.43s`
- Step 2: `1562 passed, 5 skipped in 10.87s` (case library restored)
- Step 3: `389 passed in 76.53s (0:01:16)`
- Step 4: `Accuracy Cases: 132/274 passed (48.18%)`
- Step 5: `RESYNC comlab-code base=83516af731d1725c3979a0582328a4b54c34ea3e moved 1 changed 1 gone 1 claims re-keyed 2 crosscheck rows 1`
- Step 6:
  - `register repaired: claims dropped 0, CK1690 NON_DOMAIN, crosscheck rows dropped 2`
  - `OK facts: 2236 facts, 4040 claims; domain code claims 969 each in one fact; status CONFIRMED 597, DESIGN_PARAMETER 829, PARTLY 810`
- Step 7: `49 passed in 11.11s`
- Step 8: `git status --porcelain` lists only the 11 paths in `### Files to touch ###`
- Step 9: `193 passed in 25.53s`
- P6: line 230 (`"value": 1000.0`) present before; 0 matches after

## Criteria
| # | Criterion | Status | Evidence |
|---|---|---|---|
| 1 | Every Verification step prints the after-state it names | MET | Steps 1-9 all matched expected outputs above (P1 `1562 passed, 5 skipped`, P2 `389 passed`, P3 `132/274`, Step 5 `RESYNC comlab-code ... changed 1 gone 1`, Step 6 `register repaired` + `OK facts: 2236 facts, 4040 claims`, P4 `49 passed`, Step 8 write scope only, P5 `193 passed`). |
| 2 | The 3 NEW cases of R3a fail on `BASE` and pass after; the 2 PIN cases pass on both | MET | Step 1 before: `3 failed, 2 passed in 0.44s` (3 NEW failed, 2 PIN passed). Step 1 after: `5 passed in 0.43s`. |
| 3 | This row's commits touch only paths named in `### Files to touch ###` | MET (pending Cowork commit) | `git status --porcelain` shows only paths listed in `### Files to touch ###`; no commits made per `T-AUD-1143.go.txt` (Cowork commits on promotion). |

## Decisions the task did not specify
- Followed `T-AUD-1143.go.txt` lane overrides: ran on worktree branch `agy/T-AUD-1143` without committing or pasting git branch/log, and used `PYTHONPATH` pointing inside `C:/4DApp/.agy/T-AUD-1143`.
- Applied R2a edits directly via exact text replacement rather than executing `patch_1143.py`, per task instructions.
- Left blank-line spacing at standard 2 blank lines between adjacent test functions in `test_t_aud_1114_egr_flow_code.py` after deleting `test_p0401_without_high_nox_is_not`.

## Pre-existing changes preserved
None; `git status --porcelain` was empty at `BASE` (`83516af7`).

## Rollback
Undo uncommitted changes in the worktree via `git restore` on the modified paths and remove the 3 created files (`test_t_aud_1143_p0401_without_nox_gate.py`, `T-AUD-1143.md`, `RESULT_T-AUD-1143.md`).

## Remaining risks or uncertainties
None identified within task scope. `EGR_STUCK_CLOSED` box idle NOx band and `LC-004` remain out of scope (owned by T-AUD-1240).
