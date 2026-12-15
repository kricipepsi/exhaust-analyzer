# Result

## Status
completed

## Summary
`_maf_per_litre` in `labs/comlab/registry/integration_shim.py` now returns `None` below 650 rpm (OBDLab wiki SI floor),
next to the existing `rpm > 1100` guard. An engine-off sample no longer gives 0.0 and no longer matches LC-003.
New test file covers rpm 0/600 (None) and 650/800 (number).

## Files changed
- `labs/comlab/registry/integration_shim.py` (guard + wiki comment, +2/-1)
- `labs/comlab/registry/tests/test_t_aud_672_d12_maf_rpm_floor.py` (NEW, 4 tests)
- `apps/wired/audit_tasks/progress_notes/T-AUD-826.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-826.md` (commit 2)

## Commands executed
First action, Preconditions, Verification steps 1-4 (on BASE and after), the new test alone on BASE (red), the mutant
run, py_compile, ruff, ruff `--select S`, pyright, deployed-layout import. All in the progress note.

## Validation evidence
- D12 probe: base `REPRO D12 maf_per_litre(rpm=0)=0.0 LC-003_row_matched=True vs None / False (engine off)` → after `NOREPRO D12`.
- Registry suite: base `739 passed, 5 skipped` → after `743 passed, 5 skipped in 3.40s`.
- New tests on BASE: `E       assert 2.0 is None` for rpm 0 and 600 (2 failed, 2 passed).
- Mutant `rpm <= 0.0`: `FAILED ...test_below_si_floor_is_none[600.0]`.
- ruff: All checks passed (both). pyright: 1 pre-existing error (`integration_shim.py:1150`, same as BASE line 1149).

## Criteria
1. MET: Step 1 `NOREPRO D12`; Step 2 `743 passed, 5 skipped`; Step 3 no output; Step 4 no line for this row's files.
2. MET: rpm 0 and 600 cases fail on BASE with `assert 2.0 is None` (the ratio is a number below SI).
3. MET for this row: `git show --stat c6e9c0be` lists only the two in-scope paths. `git diff 9c631113 --stat` also
   lists T-AUD-808's commits and parallel working-tree edits (not this row's).

## Decisions the task did not specify
- Base suite count is 739, not 728: tests from rows accepted after authoring. Used 739 as base (SOFT).
- Test inputs: MAF 4.0 g/s, 2.0 L, ECT 90 °C (warm), so only rpm decides.
- Docstring left as is; R1 pins a comment only.
- Criterion 3 checked on this row's commit because a parallel row committed on the same branch.

## Pre-existing changes preserved
Parallel rows' files untouched: `labs/comlab/comlab/core/fault_atlas_router.py`, `labs/gaslab/gaslab/resolution.py`,
`labs/gaslab/tests/unit/test_rule_engine.py`, `labs/gaslab/tests/unit/test_t_aud_673_d6_persistent_lean.py`,
`labs/comlab/tests/unit/test_t_aud_671_d11_stage_d.py`, notes T-AUD-808/824 and `T-AUD-824.blocker.json`.
T-AUD-808 commits `4e0ac1b6`, `b7784b2b` sit on the branch between BASE and my commit.

## Rollback
`git -C C:/4DApp/repo revert c6e9c0be` (and the note/result commit) on `audit-T-AUD-fixes-20261211`.

## Remaining risks or uncertainties
- The floor is fixed at 650 rpm; the wiki prefers vehicle curb idle ±10 % when the DNA has it. The ruling pins 650.
- Pre-existing pyright error at `integration_shim.py:1150` remains (out of scope).

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 9c631113..HEAD
b5283dae docs(T-AUD-826): progress note and RESULT
c6e9c0be fix(T-AUD-826): _maf_per_litre abstains below 650 rpm (SI floor)
b7784b2b test(T-AUD-808): persistent-lean step of test_lean_mixture_vacuum_leak_normalises expects LEAN_MIXTURE (soft SCOPE finding; revert this commit to drop)
4e0ac1b6 fix(T-AUD-808): Rule 8.9 keeps a persistent LEAN_MIXTURE; only a confirmed CAM_TIMING_RETARDED_MAF removes it via _resolve_lean_timing_cosurvival (T-AUD-673 D6, D16)
(plus one final commit that pastes this log into this file)
```
