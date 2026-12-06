# Result

## Status
completed

## Summary
Slice 3 of the v1 test retirement. In `labs/comlab/tests/unit/test_symptom_prior.py` and `test_tag_discriminator.py`
the 21 V1_ONLY tests are deleted (R1). Both module fixtures now build the v2 path (`use_v2_registry=False` dropped, R2)
and are named `router_v2`. All 6 SHARED tests pass on v2 and are KEPT (DELETED-ON-V2 = 0). Unused helpers and imports
are removed (R3). Step 1 prints `SLICE OK T-AUD-152 deleted 21 kept 6`, step 2 prints nothing, and the COMLab suite
runs `574 passed` (S = 595).

One SOFT finding (CONTRADICTION, `progress_notes/T-AUD-152.blocker.json`, validator `OK`, `stopped: false`). R2
converts only by dropping the v1 switch. But `v1_slice_check.py:61` also fails a kept SHARED test that takes a fixture
named `router`, so after the R2-only conversion step 1 printed `SLICE FAIL T-AUD-152 6 error(s)`. I followed the
checker's documented convention ("converted tests use `router_v2`", `:6`) and renamed the fixture. The rename is in its
own commit (`a4cbde18`).

## Files changed
- `repo/labs/comlab/tests/unit/test_symptom_prior.py` (MODIFY, committed)
- `repo/labs/comlab/tests/unit/test_tag_discriminator.py` (MODIFY, committed)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-152.md` (CREATE, uncommitted)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-152.blocker.json` (CREATE, uncommitted; authorised by the header)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-152.md` (CREATE, uncommitted)

Branch and log:
```
$ git -C C:/4DApp/repo branch --show-current
fix/T-AUD-152
$ git -C C:/4DApp/repo log --oneline f8f232be..HEAD
a4cbde18 test(T-AUD-152): name the converted v2 fixture router_v2
6998d270 test(T-AUD-152): retire v1 router from test_symptom_prior.py and test_tag_discriminator.py
```
Base `f8f232be` is the tip of the previous accepted row (Ledger: T-AUD-151 accepted).

## Commands executed
- First action: `git branch --show-current && git status --porcelain && pytest -q tests | tail -1` → `fix/T-AUD-152`,
  clean, `595 passed in 11.62s`.
- Preconditions loop → `checked`, no `MISSING`.
- Step 1 before the edit → `SLICE FAIL T-AUD-152 27 error(s)` (= P1).
- Edits with a throwaway AST helper in `C:/4DApp/recheck/T-AUD-152/` (it removes top-level functions by name), a `sed`
  to drop `use_v2_registry=False` from both fixtures, a `sed 's/\brouter\b/router_v2/g'` on both files, and a removal
  of emptied section headers and unused imports.
- `pytest -q tests/unit/test_symptom_prior.py tests/unit/test_tag_discriminator.py` → `7 passed`.
- `py_compile`, `ruff check`, `ruff check --select S`, `pyright` on both files; `from wired import diagnose` import check.
- Verification steps 1-3 and `git status --porcelain` (below).
- `validate_blocker_record.py progress_notes/T-AUD-152.blocker.json` → `OK`.

## Validation evidence
From `C:/4DApp/repo/labs/comlab`, `PYTHONDONTWRITEBYTECODE=1`, HEAD `a4cbde18`:
- Step 1: `SLICE OK T-AUD-152 deleted 21 kept 6`. The previous decisive failure (`SLICE FAIL … 27 error(s)`, then
  `6 error(s)`) is gone, and there is no `ERROR` line.
- Step 2: no output (rg exit 1).
- Step 3: `574 passed in 9.65s`. There is no failed, error or skipped count.
- `git status --porcelain` (before the RESULT and blocker JSON were written):
  `?? apps/wired/audit_tasks/progress_notes/T-AUD-152.md`.
- ruff: `All checks passed!`. pyright: 2 errors, both pre-existing in the unchanged `_make_request`
  (`maf_status`/`map_status`, `test_symptom_prior.py:103-104`). The HEAD copies of the 2 files had 4 such errors.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 → `SLICE OK T-AUD-152 deleted 21 kept 6`; D + K = 27; no `ERROR` line |
| 2 | MET | step 2 `rg` → no output |
| 3 | MET | step 3 → `574 passed in 9.65s`; S − N = 595 − 574 = 21 ≥ D = 21 |
| 4 | MET | note § `Decisions — the 27 tests`: 27 rows with name, class and decision; no DELETED-ON-V2 rows |

## Decisions the task did not specify
- The step-1 checker needs the fixture name `router_v2`, and R2 does not say so. I renamed the fixture and its 6
  users. See the soft finding in the blocker JSON. Only the identifier changed: no assert value or fixture value.
- I removed the section comment headers that had no tests left under them, as part of their tests' deletion.
- I kept the module docstrings that list criteria (a)-(e) of the deleted tests, because R3 says to change nothing else.
- I removed the imports in `test_tag_discriminator.py` that only the deleted `_make_request` used (R3).

## Pre-existing changes preserved
The tree was clean at the start (`git status --porcelain` empty). There was nothing to preserve.

## Rollback
Revert `a4cbde18` (the rename only), or both commits, on `fix/T-AUD-152`.
To remove the note, the blocker JSON and the RESULT, delete these untracked files.

## Remaining risks or uncertainties
- If Cowork rules that R2 forbids the rename, the checker needs another way to see a converted fixture. That ruling
  belongs to Cowork.
- The same `router` → `router_v2` question can come back in the later slices (T-AUD-153 to T-AUD-155), wherever a
  SHARED test takes a module fixture named `router`.
- Time: 3 min (194 s) from First action to finish, measured from `date -u` stamps. The context use is ABSENT.
