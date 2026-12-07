# Result

## Status
completed

## Summary
The router `labs/comlab/comlab/core/fault_atlas_router.py` no longer defines the 21 R1 v1-only symbols. The 44 test
cases that tested only those symbols are deleted (3 files, plus `TestOperatorEvaluator` and the two
`generate_remediation` tests). R3 removed the 9 imports that ruff then reported as F401. The router went from 2187 to
802 lines. One commit, `471180d1`, on `fix/T-AUD-163`. No push.

## Files changed
- `repo/labs/comlab/comlab/core/fault_atlas_router.py` (MODIFY: 1 insertion, 1387 deletions)
- `repo/labs/comlab/tests/unit/test_fault_atlas_router.py` (MODIFY: 107 deletions)
- `repo/labs/comlab/tests/unit/test_t_aud_77_rich_trim_gates.py` (DELETE)
- `repo/labs/comlab/tests/unit/test_t_aud_79_trim_gates_g5c.py` (DELETE)
- `repo/labs/comlab/tests/unit/test_t_aud_83_map_gates_g7.py` (DELETE)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-163.md` (CREATE, untracked)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-163.md` (CREATE, untracked)
- `C:/4DApp/recheck/T-AUD-163/after.json` (CREATE, step 4 output)

## Commands executed
- First action, preconditions, and steps 1-2 before the edit (exactly as in the task).
- `pytest --collect-only` over the R2 targets → `44 tests collected`.
- R1: an inline `python -I -` AST script (stdin, no file) that deletes each R1 definition from decorator to
  `end_lineno`, plus the blank lines after it.
- R2: `git rm` of the 3 files; `sed -i '265,369d'` and a delete of docstring lines 5-6 in `test_fault_atlas_router.py`.
- R3: `C:/4DApp/.venv-loop/Scripts/ruff.exe check --no-cache --select F401 --fix <router>`.
- Steps 1-5 of `### Verification ###`; `py_compile`; `py -m ruff check --select S`; `py -m pyright` (after, and on
  HEAD copies under `/tmp/t163`); deployed-layout import of `wired.diagnose`.

## Validation evidence
- Step 1: `DEAD 0` (before: `DEAD 21`, P1).
- Step 2: `466 passed in 8.80s` / `193 passed in 8.24s` / `79 passed in 5.24s`. Before: `510 / 193 / 79 passed` (P2).
  No `failed`, `error` or `skipped`.
- Step 3: `All checks passed!`.
- Step 4: `changed 0 of 314`, `family accuracy 223 of 314 (before 223)`, `gained 0 lost 0`.
- Step 5: `1`. The only added line is `+from typing import Any, TypedDict, cast`. `git status --porcelain` shows only the
  note and this RESULT.
- Previous decisive failure is gone: `DEAD 21` → `DEAD 0`. Pyright on the router: 3 errors at HEAD (all in the deleted
  `execute_triage_loop`), 0 now.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | step 1 → `DEAD 0` (P1 `DEAD 21` before the edit) |
| 2 | MET | step 2 → `466 passed` / `193 passed` / `79 passed`, no failed/error/skipped |
| 3 | MET | step 3 → `All checks passed!` |
| 4 | MET | step 4 → `changed 0 of 314`, `family accuracy 223 of 314 (before 223)`, `gained 0 lost 0` |
| 5 | MET | step 5 → `1`; added line `from typing import Any, TypedDict, cast` |

## Decisions the task did not specify
- The section banner comments that head only deleted members stay in the router, because R1 says "Change no other
  line". They are: the module "PID resolver" banner and its two comment lines, and the class banners "§4.2 step 6",
  "§4.2 steps 2 + 3 + 4", "§4.2 step 5 + scoring" and "Remediation lookup". They are now orphans; four stack above the
  "§4.2 step 7" banner. Cowork can delete them in one hunk if wanted.
- R2's "comment header line" `# evaluate_operator — §4.2 step 6`: I deleted the whole 3-line banner (`# ===`, title,
  `# ===`), so no orphan rule lines are left.
- Blank lines: I deleted the blank lines that follow each deleted definition, so the kept neighbours keep their
  original 2-line (module) or 1-line (class) spacing.
- I amended the first commit (local, unpushed, on `fix/T-AUD-163`). That commit held only the 3 file deletions: my
  `git add` failed because `git rm` had already staged them. Deliverable 1 requires one commit.

## Pre-existing changes preserved
None existed: `git status --porcelain` was empty at the first action.

## Rollback
`git -C C:/4DApp/repo reset --hard 4489b35f` on `fix/T-AUD-163` (or drop commit `471180d1`). Delete the note, the RESULT
and `C:/4DApp/recheck/T-AUD-163/after.json`.

## Remaining risks or uncertainties
- Stale comments outside the router still name the deleted symbols (no code calls them). They are in
  `comlab/schemas/ingestion.py` (`# consumer: v1 execute_triage_loop only …`), `comlab/analytics/delta_engine.py:12`,
  `registry/integration_shim.py:344` (`_PID_SOURCES`), `apps/wired/wired/composition.py:433` and 572-614, and the
  router's own `TriageVerdict` docstring ("from execute_triage_loop → route()"). They are out of scope here; they are
  probably T-AUD-167 material.
- Module constants that only the deleted code read are now unused (T-AUD-167, by the task).
- Pyright: the test file has 6 errors (`No parameter named "maf_status"/"map_status"`). All 6 are present at HEAD
  `4489b35f` (lines 147/148/547/548/584/585), so this task did not cause them.
- `audit/tools/baseline.sh` and `isolation.py`: NOT RUN, because the task names step 2 as the only repo-wide gate.

## Branch and log
```
$ git -C C:/4DApp/repo branch --show-current
fix/T-AUD-163
$ git -C C:/4DApp/repo log --oneline 4489b35f..HEAD
471180d1 refactor(T-AUD-163): retire 21 dead v1 router members and their v1-only tests
```
