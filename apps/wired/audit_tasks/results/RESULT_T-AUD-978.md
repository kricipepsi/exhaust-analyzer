# Result

## Status
completed

## Summary
`labs/gaslab/gaslab/resolution.py::apply_differentiators` now uses the ontology (T-AUD-970) and GASWIKI-06B bands for
the five R1 cam-timing comparisons. A new test file has one case per R1 line. Each case puts the R1 quantity between the
old and the new edge and keeps its cam fault. The five cases fail on BASE `4b35c252` and on the R1 mutant (fault
removed, `got []`), and pass after. The gaslab suite goes from `379 passed, 1 skipped, 4 deselected` to
`384 passed, 1 skipped, 4 deselected`.

## Files changed
- `repo/labs/gaslab/gaslab/resolution.py`: lines 352, 353, 354, 376, 392 (the R1 comparisons; comments kept, `; T-AUD-978` appended)
- `repo/labs/gaslab/tests/unit/test_t_aud_978_resolution_cam_bands.py` (new, 5 parametrised cases)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-978.md` (new)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-978.md` (new)

## Commands executed
- First action: `cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD` -> clean, `audit-T-AUD-fixes-20261211`, `4b35c252`
- Preconditions command -> no `MISSING`, count `5`
- Verification 1-4 on BASE and after (outputs below)
- Sample derivation: `C:/4DApp/.venv/Scripts/python -c` calling `lambda_chem` and `apply_differentiators` on each sample and a control (table in the note)
- Mutant: `git stash push -- labs/gaslab/gaslab/resolution.py`, run new file, `git stash pop`
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on the touched `.py` files; import sanity `from wired import diagnose`

## Validation evidence
| step | BASE | after |
|---|---|---|
| 1 new file | `no tests ran in 0.43s` (absent); with the file present before R1: `5 failed in 0.51s` | `5 passed in 0.48s` |
| 2 gaslab suite | `379 passed, 1 skipped, 4 deselected in 44.94s` | `384 passed, 1 skipped, 4 deselected in 35.41s`, no failed/error |
| 3 `grep -n T-AUD-978 resolution.py` | no line | 5 lines: 352, 353, 354, 376, 392 (R1 new comparisons) |
| 4 `git status --porcelain` | empty | empty after the last commit |

Absence of the previous failure: BASE failure lines `AssertionError: CAM_TIMING_<...> inside the GASWIKI-06B band should survive, got []` (x5) no longer occur. Mutant (R1 reverted): `5 failed in 0.48s`.
Lint/type: ruff `All checks passed!` (both, and `--select S`); pyright `0 errors, 0 warnings, 0 informations`; import `ok`.
P1 pin: `grep -c "2500" labs/gaslab/gaslab/resolution.py` -> `39`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Verification steps 1-4 print the after-state (table above) |
| 2 | MET | `5 failed` on BASE, failure lines `got []` recorded in the note § Red gate |
| 3 | MET | `git show --stat 826cd9b8`: only `resolution.py` and the new test file; the last commit holds only the note and this RESULT |

## Decisions the task did not specify
- Sample values (table in the note): case 4 idle λ 0.8950 instead of the "for example" 0.90; cases 3 and 5 use 2500-rpm CO2 10.0 % to reach the λ_high band at low O2 (the blocks have no CO2 gate). Each sample was checked against a control inside the old band that survives on BASE, so the R1 quantity is the only deciding condition.
- The test file declares its own `_DNA` (the `test_resolution._dna()` defaults) as the sibling `test_t_aud_673_*` files do, rather than importing private helpers from `test_resolution.py`.
- R1 also narrows two bands (MAF 2500 O2 max 2.5 -> 2.0; MAP idle λ min 0.75 -> 0.82). Applied as mandated; R2 tests only the widened edge. The suite stays green.

## Pre-existing changes preserved
Tree was clean at BASE. Cowork's commit `16f1c1fe ledger: register T-AUD-980` (`apps/wired/audit_tasks/PROGRESS.md` only) landed on this branch during the session, between BASE and my first commit; untouched.

## Rollback
`git -C C:/4DApp/repo revert <the two T-AUD-978 commits>` on `audit-T-AUD-fixes-20261211`, or `git restore --source 4b35c252 -- labs/gaslab/gaslab/resolution.py` and delete the new test file on the branch.

## Remaining risks or uncertainties
- The `_cam_map_idle` docstring in `tests/unit/test_resolution.py` states λ≈0.755; the real `lambda_chem` is 0.8383 (inside the new MAP band). Stale, out of scope.
- The claim registers (GK0060, GK0061, high-idle GK rows) still state the old bands; Cowork resyncs them (out of scope).
- `audit/tools/baseline.sh` and `isolation.py`: NOT RUN (not in this task's Verification; the diff touches only gaslab and the full gaslab suite ran).

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 4b35c252..HEAD   (run before the last commit)
826cd9b8 fix(T-AUD-978): align resolution.py cam-timing bands with ontology and GASWIKI-06B
16f1c1fe ledger: register T-AUD-980 (new-book facts to the wiki)   <- Cowork's, not this row's
```
The last commit, `docs(T-AUD-978): progress note and result`, adds only the note and this RESULT on top of `826cd9b8`;
its hash cannot appear in the file it commits.
