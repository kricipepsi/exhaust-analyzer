# T-AUD-837 progress note

Task: `repo/apps/wired/audit_tasks/T-AUD-837_logic_fix_o2_wideband_status_837(1).md` (plan: NONE).
Defect: T-AUD-674 D4 (`audit/logic_20261213/triage/S3.md` line 13).

## Baseline (BASE = 343266c9)

First action (`git status --porcelain && git branch --show-current && git rev-parse --short HEAD`): no status lines;
branch `audit-T-AUD-fixes-20261211`; sha `343266c9`. Preconditions: `checked`, no `MISSING`.

Verification on BASE:
```
1. REPRO D4 fuel_system_status->NO_FAULT vs WIDEBAND_OFFSET_CANDIDATE (canonical key ignored)
2. 590 passed in 2.11s
3. 284 passed in 66.46s (0:01:06)
4. (empty)
```

## Readiness

- (a) Starting state matches the task: clean tree, branch `audit-T-AUD-fixes-20261211`, BASE 343266c9, probe REPRO, 590/284 passed.
- (b) The test fails for the intended reason: `_wideband_passthrough` reads only `fuel_sys_status`
  (`o2_normalizer.py:178`), so CL given as `fuel_system_status` gives `is_closed_loop=False` and NO_FAULT.
- (c) Independent expected value: ECT 90 >= 75 (warm), CL, no WOT, no DFCO; |1.15 - 1.0| = 0.15 > 0.05
  (`_WIDEBAND_OFFSET_THRESHOLD`) gives `WIDEBAND_OFFSET_CANDIDATE`. The test asserts this value.
- (d) No contradiction. The triage row names the fallback pattern (`analytics_preconditions.py:72-74`). No existing test
  asserts the defect (`tests/unit/test_o2_normalizer.py` uses only the legacy key), so no R3 re-pin is expected.
- (e) Teach-back: `_wideband_passthrough` reads `fuel_system_status` first and falls back to `fuel_sys_status`. The
  decisive check is the probe printing `NOREPRO D4` and the new test (CL via `fuel_system_status`, ratio 1.15 gives
  `WIDEBAND_OFFSET_CANDIDATE`) passing, failing with R1 reverted.

Signatures: `_wideband_passthrough(self, pids: dict[str, Any]) -> tuple[float, O2NormalizationMode, O2FailureMode]`,
unchanged; raises `PIDValidationError` unchanged. Boundary cases: canonical key absent (legacy read), both absent
(`from_wire(None)` as before), canonical `None` (falls back to legacy, as in the cited pattern).
Approach chosen: the cited canonical-first fallback. Rejected: reading only the canonical key (breaks legacy callers
and the probe's legacy branch).

## Assumptions worked past

- The new test goes at `labs/obdlab/tests/test_t_aud_674_d4.py` as R2 names, beside `tests/test_t_aud_96_ve_skew.py`,
  not under `tests/unit/`.
- During the mutant check I used `git stash push -- labs/obdlab/obdlab/core/o2_normalizer.py` (path-limited) and
  `git stash pop`. `git stash list` was empty afterwards. The parallel rows' files were not touched.
- A mid-run obdlab suite showed `4 failed, 598 passed` while parallel rows T-AUD-839/842 were mid-edit (their untracked
  tests `test_t_aud_674_d6.py`, `test_t_aud_674_d9.py`). With those two files ignored: `593 passed` (590 + 3). After
  they committed (c31578c9, 36a21c4a): `602 passed`, no failure. None of the 4 was in this row's files.

## Red gate (BASE)

`pytest -q tests/test_t_aud_674_d4.py` on BASE: `1 failed, 2 passed`. Failure line:
`E AssertionError: assert <O2FailureMod...T: 'NO_FAULT'> == <O2FailureMod...ET_CANDIDATE'>`
(`test_canonical_fuel_system_status_cl_gives_offset_candidate`). Mutant (R1 reverted via path stash):
`FAILED tests/test_t_aud_674_d4.py::test_canonical_fuel_system_status_cl_gives_offset_candidate`, `1 failed, 2 passed`.

## VERIFICATION GATE

```
1. NOREPRO D4                       (base: REPRO D4 ... canonical key ignored)
2. 602 passed in 2.00s              (590 base + 3 this row + 9 parallel rows 839/842; no failed/error)
3. 284 passed in 55.02s             (unchanged)
4. only ?? progress_notes/T-AUD-837.md (this note, commit 2) and parallel notes T-AUD-839/842/850.md
```
Task-end gate: py_compile OK; `ruff check` both files: All checks passed; `ruff check --select S` on
`o2_normalizer.py`: All checks passed (test file: 3 x S101 pytest `assert`, the suite idiom); pyright 1.1.410 on both
files: rc=0, `0 errors, 0 warnings, 0 informations`; import sanity `from wired import diagnose`: ok; `audit/tools/isolation.py`: `violations: 0`.
`baseline.sh`: NOT RUN (the task's Verification names the two suites; not required by the row).
Verdict: CLEAN.

## CODE REVIEW

- Scope: one 3-line change in `_wideband_passthrough` (`o2_normalizer.py:178-180`), one new test file. No drive-by edit.
- Contracts: no new field, key or enum. Anti-orphan: nothing new to read.
- Provenance: no new numeric literal.
- Boundaries: no cross-lab import.
- Tests: no network; 3 cases (decisive canonical CL, legacy CL guard, canonical OL guard).
- R3: no existing test asserted the defect; no re-pin.
Verdict: CLEAN.

## Time

phase | start | end | minutes | context at end
---|---|---|---|---
implement + verify | 2026-12-15T00:11:15Z | 2026-12-15T00:15:34Z | 4.3 (259 s, `date -ud` difference) | ABSENT
