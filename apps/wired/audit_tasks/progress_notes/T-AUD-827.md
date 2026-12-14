# T-AUD-827 progress note

Task: `apps/wired/audit_tasks/T-AUD-827_logic_fix_nofire_low_certainty_827(1).md`. Plan: NONE.

## Baseline (First action, 2026-12-14T23:41:30Z)

`git status --porcelain`: two untracked files of a parallel row (`apps/wired/audit_tasks/progress_notes/T-AUD-824.blocker.json`,
`T-AUD-824.md`); they were gone at the later Verification step 5 (moved by their own row). Branch
`audit-T-AUD-fixes-20261211`. `BASE=47f090a8`. Preconditions: `checked`, no `MISSING`. T-AUD-826 is `done` in the ledger
(`PROGRESS.md:91`).

Verification on BASE:
1. `REPRO D14 confidence_score=0.0 processing_confidence_rating=HIGH_ASSURANCE vs LOW_CERTAINTY/DEGRADED_ASSURANCE`
2. `743 passed, 5 skipped in 4.09s` (task says 728 passed, 5 skipped)
3. no output
4. `284 passed in 37.96s` (task says 282 passed)
5. empty

## Readiness

- (a) Start state matches: branch, clean tree for this row, probe REPRO. The suite counts differ from the spec (743 vs
  728, 284 vs 282), from rows accepted after the spec was written (T-AUD-826 added `test_t_aud_672_d12_maf_rpm_floor.py`).
  Soft STATE-MISMATCH, recorded in `T-AUD-827.blocker.json`; the measured base counts are the reference.
- (b) NEW test fails on BASE for the intended reason: `E       AssertionError: assert 'HIGH_ASSURANCE' == 'LOW_CERTAINTY'`
  (`1 failed in 0.41s`).
- (c) Independent expected value: the no-fire branch (`integration_shim.py:1530-1542`) sets `confidence_score` 0.0;
  0.0 < `_TIER_DEGRADED_MIN` 0.50 (`labs/comlab/comlab/core/lab_pipeline_aggregator.py:72`), so the band is
  LOW_CERTAINTY. The test asserts 0.0 and LOW_CERTAINTY; they agree.
- (d) No contradiction. `test_t_aud_132_assurance_label.py` checks only the winner-branch literal (line 1569), which
  R1 does not touch.
- (e) Teach-back: change one literal in the `elif winner is None:` branch of `_translate_to_output` from HIGH_ASSURANCE
  to LOW_CERTAINTY, and add one test that `route_case({})` gives score 0.0 and rating LOW_CERTAINTY. The decisive check
  is probe D14 printing `NOREPRO D14` and the new test passing, with the registry and wired suites otherwise unchanged.

## Assumptions worked past

- Base suite counts are the measured 743 passed, 5 skipped and 284 passed, not the spec's 728 and 282 (soft finding).
- Test drives `route_case({})`, the same entry the probe uses, so it covers the real no-fire path.

## Implementation

- `labs/comlab/registry/integration_shim.py:1542`: in the `elif winner is None:` branch, `"HIGH_ASSURANCE"` →
  `"LOW_CERTAINTY"` (R1). No other branch. `LOW_CERTAINTY` is a member of `ConfidenceLit`
  (`labs/comlab/comlab/schemas/response.py:27`), so no consumer meets an unknown value.
- NEW `labs/comlab/registry/tests/test_t_aud_672_d14_nofire_rating.py` (R2). Mutant = BASE literal HIGH_ASSURANCE: the
  test fails with `assert 'HIGH_ASSURANCE' == 'LOW_CERTAINTY'` (recorded above).
- Commit 1: `4b055bb3`.

## VERIFICATION GATE

Run from `C:/4DApp/repo` after commit 1:
1. `NOREPRO D14` (base: `REPRO D14 ... HIGH_ASSURANCE`). Previous failure absent.
2. `744 passed, 5 skipped in 3.62s` = base 743 + 1 NEW test; no `failed`, no `error`.
3. no output (HTML restored).
4. `284 passed in 38.15s`, same as base.
5. Before commit 1: only this row's 4 paths. After commit 2: empty for this row.

Task-end gate items: py_compile OK; `py -m ruff check` and `--select S`: `All checks passed!` on both files. pyright:
`1 error` at `integration_shim.py:1150` (`"+" not supported for "float | None"`), pre-existing: `git blame -L 1150,1150`
gives commit `cca684563`, and this row's diff is only `@@ -1542 +1542 @@`. The test file has 0 errors.

Criterion 3: `git diff 47f090a8 --stat` also lists `PROGRESS.md` and three T-AUD-824 files. They come from commits
`809568e2`, `c389391d` (T-AUD-824 row) and `0a7f29d6` (Cowork ledger), made on the shared branch during this run.
`git show --stat 4b055bb3` lists only this row's two paths.

Verdict: CLEAN-WITH-FINDINGS (pre-existing pyright error at line 1150; not caused by this row).

## CODE REVIEW

- Scope: one literal on one line, plus one new test file. No drive-by change. CLEAN.
- Contracts: no new field; the rating value is an existing `ConfidenceLit` member. CLEAN.
- Provenance: no new numeric literal. The 0.50 band edge is cited in the test docstring (`_TIER_DEGRADED_MIN`). CLEAN.
- Boundaries: no new import across labs. CLEAN.
- Tests: no network; drives `route_case({})`, the probe's own entry point. CLEAN.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → commit 1 | 2026-12-14T23:41:30Z | 2026-12-14T23:44:43Z | 3.2 | ABSENT |
| commit 1 → finish | 2026-12-14T23:44:43Z | 2026-12-14T23:45:25Z | 0.7 | ABSENT |
