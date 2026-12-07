# Result

## Status
completed

## Summary
SF-001/SF-002 now gate on `none_present` P0131/P0132 (GATING), and a satisfied `none_present` DTC row no longer counts
for firing predicate (b) in `_score_rule_raw` or `_prune_attribution` (R1, R2). P0131 at 0.15 V routes to SF-009,
P0132 at 0.90 V to SF-003, and an empty payload fires no rule (MW-006 used to win). Edits are Cowork's rehearsal,
byte-identical. Suites equal P2; corpus unchanged.

## Files changed
- `repo/labs/comlab/registry/rules/sensor_fault.json` (MODIFY, via `add_dtc_exclusion.py`, printed `ok`)
- `repo/labs/comlab/registry/integration_shim.py` (MODIFY, `git apply --include=… rehearsal.patch`)
- `repo/labs/comlab/registry/tests/test_t_aud_108_o2_dtc_ranking.py` (CREATE, copied unchanged)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-108.md` (CREATE)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-108.md` (CREATE)
- `C:/4DApp/recheck/T-AUD-108/after.json` (RUNTIME, overwritten by step 3)

## Commands executed
- First action and Preconditions (verbatim): `fix/T-AUD-108`, empty porcelain, `rehearsal`, `checked`, no `MISSING`.
- Red gate: `cd labs/comlab && $PY -m pytest -p no:cacheprovider -q registry/tests/test_t_aud_108_o2_dtc_ranking.py`
  → `7 failed, 5 passed` (= P1).
- `$PY -I C:/4DApp/recheck/T-AUD-108/add_dtc_exclusion.py labs/comlab/registry/rules/sensor_fault.json` → `ok`.
- `git apply --include=labs/comlab/registry/integration_shim.py C:/4DApp/recheck/T-AUD-108/rehearsal.patch` → clean.
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S` → `All checks passed!`; pyright 1.1.410 → `0 errors`.
- `### Verification ###` steps 1-4 verbatim.

## Validation evidence
- Step 1: `527 passed, 5 skipped in 2.17s`; `614 passed in 10.85s`; `case_library.html` restored.
- Step 2: `193 passed in 8.20s`; `79 passed in 5.15s`; `416 passed, 2 skipped in 1.03s`.
- Step 3: `changed 0 of 314`; `family accuracy 224 of 314 (before 224)`; `gained 0 lost 0`.
- Step 4: no output (grep exit 1). The unfiltered `diff` against `rehearsal.patch` is also empty (exit 0).
- Previous decisive failure absent: the 7 red tests (wrong winners SF-001/SF-002, MW-006 on empty payload, missing
  `dtc_evidence` rows) now pass; registry 515 → 527 passed.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | steps 1-3 output above equals P2 |
| 2 | MET | step 4 prints nothing; `cmp` of the test file prints nothing (exit 0) |
| 3 | MET | `6bc702f` holds exactly the three R3 files (`3 files changed`); porcelain empty after the docs commit (see Decisions) |

## Decisions the task did not specify
- The note and this RESULT live in the clone, so porcelain cannot be empty right after the R3 commit. I committed them
  in a second commit `docs(T-AUD-108): progress note and RESULT` on `fix/T-AUD-108`, per the T-AUD-105 precedent
  (`05ddec2`). The R3 commit holds only the three R3 files. Step 4 (`-- labs`) is unaffected.

## Pre-existing changes preserved
None existed: `git status --porcelain` was empty at First action.

## Rollback
`git revert 6bc702f` on `fix/T-AUD-108`, or rebuild the branch from `e4c62b5`. No push was made.

## Remaining risks or uncertainties
- None found. I did not check which corpus cases carry P0131/P0132; step 3 shows no verdict moved.

## git
```
$ git -C repo branch --show-current
fix/T-AUD-108
$ git -C repo log --oneline fix/T-AUD-107..HEAD
<docs commit>  docs(T-AUD-108): progress note and RESULT   (this file's own commit; hash cannot be self-quoted)
6bc702f fix(T-AUD-108): O2 circuit DTC excludes SF-001/SF-002; none_present row is not firing evidence; tests
e4c62b5 T-AUD-108: SF circuit-DTC ranking spec (rehearsed)
```
