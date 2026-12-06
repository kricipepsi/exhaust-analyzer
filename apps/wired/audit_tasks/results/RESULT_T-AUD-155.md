# Result

## Status
completed

## Summary
Slice 6 of 6 of the v1 test retirement. Of the 32 tests in `## T-AUD-155` of `codeaudit/v1_test_slices.md`, 30
V1_ONLY tests are deleted (R1). The 2 SHARED tests were moved to `router_v2` and both pass with no assert changed, so
both are KEPT (R2). No test is DELETED-ON-V2. This was the last slice, so the v1 fixture `router` and the v1 helper routers
`_misfire_loc_router`, `_maf_lin_router` and `_nostart_router` are deleted (R3a). `_nostart_request` and five imports
had no user left and are deleted too (R3). No v1 switch is left in `labs/comlab/tests`. The per-test table is in
`progress_notes/T-AUD-155.md`.

## Files changed
- `repo/labs/comlab/tests/unit/test_fault_atlas_router.py` (5+/983−), commit `f1c36399`.
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-155.md` (new, uncommitted).
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-155.md` (new, uncommitted).

## Commands executed
- First action: `git branch --show-current && git status --porcelain && pytest -q tests | tail -1` → `fix/T-AUD-155`,
  clean tree, `543 passed in 9.99s` (S = 543).
- Preconditions loop → `checked`, no `MISSING`.
- Step 1 before any edit → `SLICE FAIL T-AUD-155 32 error(s)` (= P1).
- Converted-test run: `pytest -q <test_build_differential_siblings_from_kg_node> <test_stripped_fault_ids_absent_from_live_router_registry>` → `2 passed in 0.53s`.
- Edit: a Python AST script deleted the 35 named defs (30 tests and 5 helpers/fixture), the emptied banners and docstring
  line 7. `sed` removed the unused imports.
- `py -m py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath ...` on the file.
- Verification steps 1-3 (below).

## Validation evidence
- Step 1: `SLICE OK T-AUD-155 deleted 30 kept 2`, with no `ERROR` line. The previous failure `SLICE FAIL T-AUD-155 32 error(s)` is gone.
- Step 2: `rg -n "use_v2_registry=False|USE_V2_REGISTRY.{0,4}0|execute_triage_loop" tests` → no output (exit 1).
  Before the edit it matched lines 7, 71, 984, 1152 and 1386, and every `execute_triage_loop` call.
- Step 3: `513 passed in 9.08s`, with no failed, error or skipped. S − N = 543 − 513 = 30 = D.
- `git status --porcelain` after commit: only `?? progress_notes/T-AUD-155.md` and `?? results/RESULT_T-AUD-155.md`.
- ruff: `All checks passed!`. ruff S: 64 × S101 only (HEAD: 173 × S101). pyright: 6 errors, identical to HEAD copy
  (pre-existing `maf_status`/`map_status` kwargs, untouched lines).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 `SLICE OK T-AUD-155 deleted 30 kept 2`; 30 + 2 = 32; no `ERROR` line |
| 2 | MET | step 2 prints nothing |
| 3 | MET | step 3 `513 passed in 9.08s`; S − N = 30 ≥ D = 30 |
| 4 | MET | `progress_notes/T-AUD-155.md` § Decisions (32 tests): 32 rows with name, class and decision. No DELETED-ON-V2, so no failure lines are needed |

## Decisions the task did not specify
- Module docstring line 7 (`- execute_triage_loop() 5-phase walk + confidence scoring`) matched step 2. I deleted it,
  because step 2 must print nothing and no test in the file covers that method any more.
- `router_module` lost its last reader in the file. R2a forbids deleting it (although no other file imports it from this
  module), so I kept it and added `# noqa: F401  # kept per T-AUD-155 R2a` to keep the file ruff-clean. T-AUD-148 can
  drop it.
- I deleted the section banners whose section became empty. Banners that still head a kept test stay (for example
  `_resolve_pid`, which now heads the two OBD payload tests, as before).
- I deleted `_nostart_request` (R3: only the deleted no-start tests used it).

## Pre-existing changes preserved
None existed. The tree was clean at First action.

## Rollback
`git -C C:/4DApp/repo revert f1c36399` on `fix/T-AUD-155`, or reset the branch to `c28b22de`, which is not `main`.

## Remaining risks or uncertainties
- The kept test `test_stripped_fault_ids_absent_from_live_router_registry` keeps its docstring "live legacy router
  registry". It now runs on v2. The docstring is unchanged because R2 says change no assert, and I touched only what the
  conversion needs.
- Time and context: the context meter is ABSENT. The elapsed time, 3.3 min, was measured from the clock.

## Branch and log
```
$ git -C repo branch --show-current
fix/T-AUD-155
$ git -C repo log --oneline c28b22de..HEAD
f1c36399 test(T-AUD-155): retire v1 router tests 63-94 of test_fault_atlas_router.py (deleted 30, kept 2 on v2); drop v1 fixture router and helper routers
```
