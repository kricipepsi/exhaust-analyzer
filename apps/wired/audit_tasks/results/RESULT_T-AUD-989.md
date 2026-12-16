# Result

## Status
completed

## Summary
The WORN_PISTON_RINGS arm of `apply_differentiators` (`labs/gaslab/gaslab/resolution.py:496-505`) now also matches
the RULING_963 Q12 rise (R2). The rise is: idle HC 100-150, a VALID 2500 RPM sample, HC and CO both higher than at
idle, λ 0.98-1.03 at 2500 RPM, and trim ≤ −12 % or absent. With no trim, idle HC must be < 150. The old disjunct is
unchanged. The ontology route edge is unchanged (R1). The new test file
`labs/gaslab/tests/unit/test_t_aud_989_ring_route.py` covers the 17 R4 readings. Cases a, b and f2 failed on BASE and
pass now. Each of the six mutants is killed by the case that R4 names.

## Files changed
- `repo/labs/gaslab/gaslab/resolution.py` (MODIFY, +10 lines, one hunk in the ring `elif`)
- `repo/labs/gaslab/tests/unit/test_t_aud_989_ring_route.py` (CREATE, 17 tests)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-989.md` (CREATE)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-989.md` (CREATE)

## Commands executed
- First action, Preconditions, Verification 1-5 on BASE `611b4fa2` (outputs in the note § Baseline).
- `C:/4DApp/recheck/scratch/fam989/pins_sim.py labs/gaslab`: the base result of every case equals the task's `base` column.
- The red gate: the new test on BASE gave `3 failed, 14 passed` (a, b, f2).
- Mutants: `C:/4DApp/recheck/scratch/t989/mutants.py tests/unit/test_t_aud_989_ring_route.py` from `labs/gaslab`.
- Verification 1-5 after the change, plus py_compile, ruff, ruff `--select S`, pyright, import sanity and isolation.py.

## Validation evidence
```
# 1. 17 passed in 0.41s
# 2. 578 passed, 1 skipped, 4 deselected in 33.62s   (base 561 + n 17)
# 3. 322 passed in 32.02s                            (base 322)
# 4. 4                                               (base 0)
# 5. M resolution.py, ?? test file, ?? note (before the commit; the RESULT was written after this run)
```
pyright: 0 errors. ruff: clean on both files. ruff S: clean on resolution.py. The test file has 7 × S101 (assert); the
suite uses asserts in the same way (test_t_aud_988 has 10).
The previous decisive failure (a, b and f2 not routed to rings) is absent.
Mutants: the new condition is killed by [a, b, f2], the trim gate by [c], the HC rise by [d1], the CO rise by [d2],
the `< 150` rule by [f], and the validity check by [i]. Every run collected 17 tests.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | Verification 1-5 after the change, above and in the note § VERIFICATION GATE |
| 2 | MET | red gate on BASE: `FAILED test_rise_routes_to_rings[a]`, `[b]`, `[f2]`, `3 failed, 14 passed`; after: `17 passed` |
| 3 | MET | `git show --stat 79335afe` shows resolution.py and the test file; the note and this RESULT are the other two paths |

## Decisions the task did not specify
- The `fuel_trim is None → idle HC < 150` rule is written as `(fuel_trim is not None or reading.hc < 150)`, in a
  separate line from the existing `100 <= reading.hc <= 150` line. The mutant "drop < 150 rule" removes that one line.
- The validity term has no citation comment because it holds no literal. R2 asks for comments on new literals only.
- The note and RESULT go in a second commit (`docs(T-AUD-989)`), after this log was captured, so that the RESULT can
  cite the fix commit.
- baseline.sh did not run (NOT RUN). The task's Verification names the two suites, and both ran in full.

## Pre-existing changes preserved
None existed: `git status --porcelain` was empty at BASE.

## Rollback
`git -C C:/4DApp/repo revert 79335afe` (and the docs commit) on `audit-T-AUD-fixes-20261211`.

## Remaining risks or uncertainties
- The wiki discriminator table (`06a...md:121`, `:144`, `:163`) still holds the P2 values only. The task puts this
  out of scope, so Cowork updates the wiki and the registers.
- No upper cap on the 2500 RPM HC or CO (R2). A very high rise with λ in 0.98-1.03 and idle HC 100-149 routes to rings.

Branch and log (before the docs commit):
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 611b4fa2..HEAD
79335afe fix(T-AUD-989): ring arm also routes the 963-Q12 idle->2500 HC/CO rise at closed-loop lambda
```
