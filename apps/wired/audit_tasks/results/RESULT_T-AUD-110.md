# Result

## Status
completed

## Summary
Applied Cowork's `rehearsal.patch` to `labs/comlab/registry/integration_shim.py`: new `_override_boost(rule, obs)`
returns `None` when a GATING DTC row fails, and all nine C2-C9 boost sites in `_score_rule` call it. Copied the new
test unchanged. Suites and corpus equal P2; one commit on `fix/T-AUD-110`.

## Files changed
- `repo/labs/comlab/registry/integration_shim.py` (MODIFY, commit 3306add)
- `repo/labs/comlab/registry/tests/test_t_aud_110_override_dtc_gating.py` (CREATE, commit 3306add)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-110.md` (CREATE, uncommitted)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-110.md` (CREATE, uncommitted)
- `C:/4DApp/recheck/T-AUD-110/after.json` (RUNTIME, step 3)

## Commands executed
- First action + Preconditions (as written): `fix/T-AUD-110`, empty porcelain, `rehearsal`, `checked`, no `MISSING`.
- Red gate on base: `cd labs/comlab && $PY -m pytest -p no:cacheprovider -q C:/4DApp/recheck/T-AUD-110/test_t_aud_110_override_dtc_gating.py` → `4 failed, 5 passed`.
- `git apply C:/4DApp/recheck/T-AUD-110/rehearsal.patch`; `cp` of the test file.
- `py -m ruff check` (both files), `py -m ruff check --select S` (shim), `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` (shim).
- Verification steps 1-4 exactly as in the task.
- `git add <2 paths>`; `git -c user.name=Claude -c user.email=noreply@anthropic.com commit -m "fix(T-AUD-110): ..."`.

## Validation evidence
- Step 1: `536 passed, 5 skipped in 2.18s`; `614 passed in 10.72s`; `case_library.html` restored.
- Step 2: `193 passed in 8.57s`; `79 passed in 5.13s`; `556 passed, 2 skipped in 1.29s`.
- Step 3: `changed 10 of 314`; `family accuracy 223 of 314 (before 224)`; `gained 0 lost 1`. The lost case is EXT-216
  (NF-002/no_fault → SF-002/sensor_fault, R2); the other nine go NF-002 → NF-001, still no_fault.
- Step 4: no output. Full `diff` against `rehearsal.patch` exit 0; `cmp` of the test exit 0.
- Previous failure absent: new test was `4 failed, 5 passed` (`assert 0.95 is None`) on base; registry now 527 + 9 = 536 passed.
- ruff: `All checks passed!` (x2); pyright: `0 errors, 0 warnings, 0 informations`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Steps 1-3 printed P2 (above). |
| 2 | MET | Step 4 no output; `cmp` printed nothing (exit 0). |
| 3 | MET | Commit 3306add holds exactly the two R3 files (`git show --stat`: 2 files, 82+/27-); after it, porcelain shows only the untracked note (and this RESULT), which are deliverables outside the commit. |

## Decisions the task did not specify
- Criterion 3 "porcelain empty": read as empty apart from the note and RESULT, which R3 keeps out of the commit and
  Cowork commits. Recorded under `Assumptions worked past`.
- Test docstring mentions the C9 NF-002 case, but the file has no C9 test; copied unchanged per R3. The C9 effect is
  covered by the corpus run only.

## Pre-existing changes preserved
None existed (porcelain empty at start). The two spec commits 9a105a7 and 83fc693 on the branch are untouched.

## Rollback
`git -C C:/4DApp/repo reset --hard 83fc693` on `fix/T-AUD-110` only (Cowork's call), or `git revert 3306add`.

## Remaining risks or uncertainties
- No unit test pins the C9 NF-002 behaviour; only the corpus delta does (EXT-216 and nine NF-002 → NF-001 cases).
- Not pushed (Cowork pushes).

## Branch and log
```
$ git -C repo branch --show-current
fix/T-AUD-110
$ git -C repo log --oneline fix/T-AUD-114..HEAD
3306add fix(T-AUD-110): C2-C9 overrides never fire a rule whose GATING DTC row fails
83fc693 T-AUD-110: dispatch index
9a105a7 T-AUD-110: override DTC gating spec (rehearsed); T-AUD-115 registered
```
