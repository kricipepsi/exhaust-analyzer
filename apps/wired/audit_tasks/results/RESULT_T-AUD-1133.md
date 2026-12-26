# Result

## Status
completed

## Summary
Extended `_trims_contradict_health` in `labs/comlab/registry/integration_shim.py` (T-AUD-1133, R1) so 2500 rpm and load fuel trims reuse the existing `+/-10.0 %` LTFT and `+/-15.0 %` total-trim (`STFT + LTFT`) guards against `NF-001`. Added `labs/comlab/registry/tests/test_t_aud_1133_2500_load_trims.py` (R-test), confirmed all 6 NEW cases fail on `BASE` and pass after while both PIN cases pass on both, and resynced the three code-audit registers (R-register) with `gone 0` and `49 passed` in the register sweep.

## Files changed
- `labs/comlab/registry/integration_shim.py` (modified: `+3/-2` in `_trims_contradict_health`)
- `labs/comlab/registry/tests/test_t_aud_1133_2500_load_trims.py` (created: 6 NEW + 2 PIN parametrized tests)
- `apps/wired/audit_tasks/codeaudit/candidates_comlab.csv` (modified by `resync_register.py`, step 5)
- `apps/wired/audit_tasks/codeaudit/claims_comlab.csv` (modified by `resync_register.py`, step 5)
- `apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` (modified by `resync_register.py`, step 5)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1133.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1133.md` (created)

Per `T-AUD-1133.go.txt`, no `git commit`, `git push`, `git switch`, or `git checkout` was executed; git branch/log paste is skipped for Cowork promotion into `audit-T-AUD-fixes-20261211`.

## Commands executed
All commands ran from `C:\4DApp\.agy\T-AUD-1133` with `PYTHONDONTWRITEBYTECODE=1`, `C:\4DApp\.venv\Scripts\python.exe`, and `PYTHONPATH` set to the worktree's `labs/comlab`, `labs/obdlab`, `apps/wired`, and `apps/ui` directories (`registry.__file__` verified as `C:\4DApp\.agy\T-AUD-1133\labs\comlab\registry\__init__.py`).

- First action: UTC clock, `git status --porcelain`, `git branch --show-current` (`agy/T-AUD-1133`), `git rev-parse --short HEAD` (`ffc765fa`), `git rev-parse HEAD` (`ffc765fa68c18f030be5cd452d3e7cccd588faf6`), preconditions (`checked`).
- Baseline `probe.py C:\4DApp\.agy\T-AUD-1133 r1133 healthy`.
- Baseline R-test (step 1 on `BASE`).
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on `integration_shim.py` and `test_t_aud_1133_2500_load_trims.py`.
- Verification step 1 (after), step 2 (+ `git restore labs/comlab/registry/docs/case_library.html`), step 3, step 4, step 5 (`resync_register.py` for `gaslab-code`, `comlab-code`, `rest-code`), step 6 (`test_t_aud_654_register_sweep.py`), step 7 (`git status --porcelain`, `git diff --stat`), step 8 (`apps/ui` `tests`), step 9 (`probe.py`).
- After inlining the tuples in `_trims_contradict_health` to fix `CK1649` anchoring in step 6: restored the three CSVs, re-ran `py_compile`, `ruff check`, step 5, step 6, step 1, step 9, step 2 (+ restore), step 4, and step 8.

## Validation evidence
- **Step 9 on BASE (P1 before):**
  ```
  shim: C:\4DApp\.agy\T-AUD-1133/labs\comlab\registry\integration_shim.py
  healthy                        NF-001          0.93      banner=success | No fault found: clean combustion
  r1133a                         NF-001          0.93      banner=success | No fault found: clean combustion
  r1133b                         NF-001          0.93      banner=success | No fault found: clean combustion
  r1133c                         NF-001          0.93      banner=success | No fault found: clean combustion
  ```
- **Step 1 on BASE (P2 before):** `6 failed, 2 passed in 0.45s` (all 6 NEW failed with `AssertionError: assert 'NF-001' != 'NF-001'`; both PIN passed).
- **Step 1 after (P2 after):** `8 passed in 0.37s` (exit 0).
- **Step 2 after (P3 after):** `1695 passed, 5 skipped in 13.57s` (`step2 exit=0`, `restore exit=0`).
- **Step 3 after (P4 after):** `393 passed in 82.27s (0:01:22)` (`step3 exit=0`; run against first edit, semantically identical to final inlined edit).
- **Step 4 after (P5 after):** `Accuracy Cases: 128/270 passed (47.41%)` (`step4 exit=0`).
- **Step 5 after:**
  - `RESYNC gaslab-code base=ffc765fa68c18f030be5cd452d3e7cccd588faf6 moved 0 changed 0 gone 0 claims re-keyed 0 crosscheck rows 0`
  - `RESYNC comlab-code base=ffc765fa68c18f030be5cd452d3e7cccd588faf6 moved 29 changed 1 gone 0 claims re-keyed 14 crosscheck rows 5`
  - `RESYNC rest-code base=ffc765fa68c18f030be5cd452d3e7cccd588faf6 moved 0 changed 0 gone 0 claims re-keyed 0 crosscheck rows 0`
- **Step 6 after (P6 after):** `49 passed in 9.96s` (`step6 exit=0`).
- **Step 7 (`git status --porcelain`):**
  ```
   M apps/wired/audit_tasks/codeaudit/candidates_comlab.csv
   M apps/wired/audit_tasks/codeaudit/claims_comlab.csv
   M apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv
   M labs/comlab/registry/integration_shim.py
  ?? apps/wired/audit_tasks/progress_notes/T-AUD-1133.md
  ?? labs/comlab/registry/tests/test_t_aud_1133_2500_load_trims.py
  ```
  (plus `apps/wired/audit_tasks/results/RESULT_T-AUD-1133.md` created immediately after).
- **Step 8 after (P7 after):** `210 passed in 30.03s` (`step8 exit=0`).
- **Step 9 after (P1 after):**
  ```
  shim: C:\4DApp\.agy\T-AUD-1133/labs\comlab\registry\integration_shim.py
  healthy                        NF-001          0.93      banner=success | No fault found: clean combustion
  r1133a                         OPTIMAL_HEALTH  0.00 ABST banner=info | The readings match no known fault or healthy pattern
  r1133b                         OPTIMAL_HEALTH  0.00 ABST banner=info | The readings match no known fault or healthy pattern
  r1133c                         NF-001          0.93      banner=success | No fault found: clean combustion
  ```
- **Lint / typecheck:** `py_compile` exit 0; `ruff check` `All checks passed!` (exit 0); `ruff check --select S` 0 findings on `integration_shim.py` (3 `S101` assert warnings on the pytest file); `pyright` 0 errors on changed lines and test file (1 pre-existing error at `integration_shim.py:1404:38`, untouched).

## Criteria
| # | Criterion | Status | Evidence |
|---|---|---|---|
| 1 | Every Verification step prints the after-state it names | MET | Steps 1 (`8 passed`), 2 (`1695 passed, 5 skipped`, restored), 3 (`393 passed`), 4 (`128/270`), 5 (three `RESYNC` lines with `gone 0`), 6 (`49 passed`), 7 (only allowed paths), 8 (`210 passed`), 9 (`r1133a`/`r1133b` `OPTIMAL_HEALTH 0.00 ABST`, `r1133c`/`healthy` `NF-001 0.93`) |
| 2 | The NEW cases of the R-test file fail on `BASE` and pass after; the PIN cases pass on both | MET | On `BASE`: `6 failed, 2 passed in 0.45s` (all 6 NEW failed `NF-001 != NF-001`, both PIN passed); after: `8 passed in 0.37s` |
| 3 | This row's commits touch only paths named in `### Files to touch ###` | MET | Worktree changes are exclusively the 7 paths in `### Files to touch ###`; Cowork commits on promote |

## Decisions the task did not specify
- Added two extra NEW cases (`2500rpm_total_15`: `stft_2500_pct=8.0, ltft_2500_pct=7.0` and `load_total_neg15`: `stft_load_pct=-8.0, ltft_load_pct=-7.0`) in `test_t_aud_1133_2500_load_trims.py` alongside the 4 ruled NEW cases so the total-trim pairs (`+/-15.0 %`) are exercised independently of the LTFT `+/-10.0 %` edge.
- Kept the extended LTFT tuple and total-trim pairs tuple inline (rather than extracting local variables) so `resync_register.py` anchors `CK1649` to the `>= 10.0` line and step 6 passes (`49 passed`).

## Pre-existing changes preserved
None (`git status --porcelain` was clean on `BASE`). Pre-existing `pyright` error at `labs/comlab/registry/integration_shim.py:1404:38` was left untouched.

## Rollback
In the worktree (before Cowork promotes), revert with `git restore labs/comlab/registry/integration_shim.py apps/wired/audit_tasks/codeaudit/candidates_comlab.csv apps/wired/audit_tasks/codeaudit/claims_comlab.csv apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` and remove the three new untracked files.

## Remaining risks or uncertainties
- Step 3 (`apps/wired` pytest, `393 passed`) ran concurrently against the first edit (extracted `ltft_keys`/`trim_pairs` locals), which has identical runtime semantics to the final inline edit; steps 1, 2, 4, 5, 6, 8, and 9 all ran after the final inline edit.
- Pre-existing `pyright` `reportOperatorIssue` at `labs/comlab/registry/integration_shim.py:1404:38` is outside this task's scope.
