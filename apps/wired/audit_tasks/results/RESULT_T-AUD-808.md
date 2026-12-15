# Result

## Status
completed

## Summary
Rule 8.9 in `labs/gaslab/gaslab/resolution.py` no longer deletes `LEAN_MIXTURE` when the lean persists at 2500 RPM.
A persistent lean now reaches `_resolve_lean_timing_cosurvival()`, which removes it only when
`CAM_TIMING_RETARDED_MAF` confirms (persists in its GASWIKI-06B 2500 window). Probe D6 prints `NOREPRO D6`. D16 is
covered: the helper's persist branch is now reachable. One soft SCOPE finding: the existing test
`test_rule_engine.py::test_lean_mixture_vacuum_leak_normalises` step 3 asserted the D6 defect. I flipped that
assertion in its own commit `b7784b2b`. To refuse that edit, revert that commit.

## Files changed
- `labs/gaslab/gaslab/resolution.py` (Rule 8.9 branch: 2 lines removed, 2 comment lines added), commit `4e0ac1b6`
- `labs/gaslab/tests/unit/test_t_aud_673_d6_persistent_lean.py` (NEW, 2 tests), commit `4e0ac1b6`
- `labs/gaslab/tests/unit/test_rule_engine.py` (OUT OF SCOPE, soft SCOPE finding: step 3 `!=` → `==`, docstring and comment), commit `b7784b2b`
- `apps/wired/audit_tasks/progress_notes/T-AUD-808.md`, `T-AUD-808.blocker.json`, this RESULT (commit 2)

## Commands executed
- First action, Preconditions, Verification 1-4 on BASE `26b3102b` (outputs in the note § Baseline)
- NEW tests on BASE (red gate) and on a mutant copy under `C:/4DApp/recheck/T-AUD-808/gaslab`
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on touched files
- Deployed-layout import `from wired import diagnose`
- Verification 1-4 after the commits

## Validation evidence
```
1. NOREPRO D6                                     (base: REPRO D6 idle_only=LEAN_MIXTURE with_persistent_high=UNCLASSIFIED diagnose=CF-001/catalyst_failure(abstained=True) vs LEAN_MIXTURE (LC-001))
2. 355 passed, 1 skipped, 4 deselected in 24.70s  (base 353 passed, 1 skipped, 4 deselected; +2 NEW)
3. 284 passed in 40.43s                           (base 284 passed)
4. only parallel-row lines (listed below) and this row's note/result, which commit 2 adds
```
Red gate on BASE: `E AssertionError: assert [] == ['LEAN_MIXTURE']`, `1 failed, 1 passed`.
Mutant (unconditional deletion restored): `FAILED ...::test_d6_persistent_lean_keeps_lean_mixture`, `1 failed, 1 passed`.
ruff: All checks passed (both runs). pyright: `0 errors, 0 warnings, 0 informations`. Import: ok.
The previous decisive failure is gone: the probe REPRO line no longer prints.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Verification 1 `NOREPRO D6`; 2 `355 passed` (353 + 2, no failed/error); 3 `284 passed` unchanged; 4 only parallel-row lines |
| 2 | MET for R2(a); R2(b) passes on BASE by design (soft CONTRADICTION in blocker JSON) | `assert [] == ['LEAN_MIXTURE']` on BASE; mutant fails (a) |
| 3 | NOT MET as written | `git diff 26b3102b --stat` also lists the parallel-row commits made after BASE (T-AUD-816/824/826 files) and this row's out-of-scope `test_rule_engine.py`. This row's own commits: `git diff --stat 4e0ac1b6~1 4e0ac1b6` → `resolution.py`, the NEW test; `git diff --stat b7784b2b~1 b7784b2b` → `test_rule_engine.py` (soft SCOPE) |

## Decisions the task did not specify
- Base counts 353 (gaslab) and 284 (wired) replace the task's 345/282. Earlier accepted rows added tests (soft STATE-MISMATCH).
- R2(b) is a regression guard that passes on BASE. Criterion 2 is applied to R2(a) only (soft CONTRADICTION).
- Edited the out-of-scope `test_rule_engine.py` step 3, because no correct R1 fix can pass an assertion that encodes
  the D6 defect. The edit is in its own commit so it can be reverted alone (soft SCOPE).
- R2(b) uses the D6 idle reading with the 2500 RPM reading from the existing `test_cam_maf_persists_lean_retained`
  (HC 250, CO 0.2, CO₂ 12.7, O₂ 1.2, NOx 300). This makes the CAM_MAF persist gate true.

## Pre-existing changes preserved
Not touched: `labs/comlab/comlab/core/fault_atlas_router.py` (M),
`labs/comlab/tests/unit/test_t_aud_671_d11_stage_d.py` (??), and
`apps/wired/audit_tasks/progress_notes/T-AUD-824.md`, `T-AUD-824.blocker.json` (??). All are parallel rows.
Parallel-row commits on the branch after BASE (T-AUD-816, 824, 826, ledger) are not this row's.

## Rollback
`git -C C:/4DApp/repo revert b7784b2b` (the out-of-scope test edit only), then `git revert 4e0ac1b6` (the code fix and
the NEW test), on `audit-T-AUD-fixes-20261211`.

## Remaining risks or uncertainties
- `diagnose()` now gets LEAN_MIXTURE for a persistent lean. The wired suite is unchanged at 284 passed. The probe's
  `fault_family` check is not reached, because the probe returns NOREPRO on the chemical-signature conditions first.
- Cowork must decide whether to accept the out-of-scope `test_rule_engine.py` edit (commit `b7784b2b`).

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 26b3102b..HEAD -- labs/gaslab apps/wired/audit_tasks/progress_notes/T-AUD-808.md apps/wired/audit_tasks/results/RESULT_T-AUD-808.md
f401d56d docs(T-AUD-808): progress note, soft blocker record and result
b7784b2b test(T-AUD-808): persistent-lean step of test_lean_mixture_vacuum_leak_normalises expects LEAN_MIXTURE (soft SCOPE finding; revert this commit to drop)
4e0ac1b6 fix(T-AUD-808): Rule 8.9 keeps a persistent LEAN_MIXTURE; only a confirmed CAM_TIMING_RETARDED_MAF removes it via _resolve_lean_timing_cosurvival (T-AUD-673 D6, D16)
```
