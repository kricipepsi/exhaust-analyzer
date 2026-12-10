# Result

## Status
completed

## Summary
When the perception detector suppresses its comparison (`guard_suppressed` True), `_resolve_single_source` now
returns `None` for every `perception` pid (R1, helper `_perception_guarded` beside `_ff_cold`). Rules that read
`lambda_perception_delta` therefore abstain. The NEW test fails on the base (2 failed) and passes after (4 passed).
The v7 corpus moved 9 cases: all 6 P5 cases, and EXP-N002, EXP-N005 and case_001. A read-only probe shows that each
moved case reads a guarded perception result. The comlab-code register was resynced: 54 moved, 0 changed, 0 gone.

## Files changed
- `labs/comlab/registry/integration_shim.py`: `_perception_guarded`, and a 2-line guard in the perception branch (R1).
- `labs/comlab/registry/tests/test_t_aud_397_perception_guard.py`: NEW, 4 cases (R2).
- `apps/wired/tests/test_oil_cases.py`: the two MW-008 `"SF-002"` pins become `"CF-001"`.
- `apps/wired/audit_tasks/codeaudit/{candidates,claims,crosscheck}_comlab.csv`: register resync (R4).
- `apps/wired/audit_tasks/progress_notes/T-AUD-397.md`, this RESULT.

## Commands executed
- First action, Preconditions, and baseline Verification steps 1, 2 and 5. Base corpus run `20261210_142242`.
- NEW test on base: `2 failed, 2 passed`, with
  `FAILED registry/tests/test_t_aud_397_perception_guard.py::test_guarded_delta_is_none[object]` (and `[dict]`).
- Edit, then `py_compile`, `ruff check`, `ruff check --select S`, `pyright`, and Verification steps 1-4.
- Probe `C:/4DApp/recheck/T-AUD-397/probe_guard.py` (read-only, outside the clone).
- Commit 1. `resync_register.py --register comlab-code --base 0153b875` (dry run, then `--apply`). Commit 2.
- Steps 5 and 6, the apps/ui suite, `audit/tools/isolation.py`. Commit 3 (note + RESULT). Step 7.
- Every `timeout 600` became `timeout 280` to keep each command under the 5-minute limit.

## Validation evidence
Step 3, per-dimension failure counts (Accuracy cases), base `20261210_142242` → after `20261210_142502`:

| dimension | before | after |
|---|---|---|
| fault_family | 91 | 93 |
| fault_code | 156 | 156 |
| state | 8 | 8 |
| confidence | 111 | 111 |
| perception_gap | 75 | 75 |
| demotion_note_contains | 5 | 5 |

Step 4, every case it printed (`compared 314`):

| case | fault_code before → after | outcome | dimension change | in P5 | guarded read (probe) |
|---|---|---|---|---|---|
| CSV-100 | SF-002 → MF-001 | FAIL → FAIL | none | yes | 1 of 1 |
| EXP-N002 | EF-001 → MF-002 | FAIL → FAIL | fault_family PASS → FAIL | **no** | 1 of 1 |
| EXP-N005 | SF-001 → CF-001 | FAIL → FAIL | none | **no** | 1 of 1 |
| EXP-N014 | SF-002 → CF-001 | FAIL → FAIL | none | yes | 1 of 1 |
| EXP-N018 | SF-002 → CF-001 | FAIL → FAIL | none | yes | 1 of 1 |
| EXT-216 | SF-002 → MF-001 | FAIL → FAIL | none | yes | 1 of 1 |
| MECH-001 | SF-002 → CF-001 | FAIL → FAIL | none | yes | 1 of 1 |
| case_001 | EF-001 → MF-002 | FAIL → FAIL | fault_family PASS → FAIL | **no** | 1 of 1 |
| case_044 | SF-002 → CF-001 | FAIL → FAIL | none | yes | 1 of 1 |

All 6 P5 cases moved. The 3 moves outside P5 go through the rows that read the same pid, as R3 anticipated.
EXP-N002 and case_001 lost EF-001, whose DEFINITIVE evidence is `lambda_perception_delta gt 0.05`
(`labs/comlab/registry/rules/ecu_fault.json:12`). EXP-N005 lost SF-001 (`sensor_fault.json`). These two
`fault_family` regressions are the +2 in step 3. They are honest deltas: nothing was refitted (R3).

Other gates:
- Step 1: `1027 passed, 5 skipped` (P1 1023 + 4 NEW), no `failed`. Step 2: `205 passed` (= P2), no `failed`. The
  previous decisive failure (`2 failed, 203 passed`: the MW-008 pins, `assert 'CF-001' == 'SF-002'`) is gone.
- Step 5: `CLAIMS OK` for comlab (753/807), gaslab (188/191), rest (406/447) and vinlab (122/122).
- Step 6: `OK facts: 2087 facts, 3803 claims; ...`.
- Step 7: empty after commit 3.
- R4 dry run: `RESYNC comlab-code base=0153b875 moved 54 changed 0 gone 0 claims re-keyed 41 crosscheck rows 29 (dry run)`.
- Repo-wide: apps/ui `138 passed` (= P3). Isolation `violations: 4` (unchanged). pyright `0 errors`. ruff clean,
  except 2 × S101 (`assert`) in the NEW test, the pytest idiom.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | NEW test: base `2 failed, 2 passed`, after `4 passed`. Step 1 `1027 passed, 5 skipped`, step 2 `205 passed`, no `failed` |
| 2 | MET | Both tables above. P5: all 6 moved. Outside P5: EXP-N002, EXP-N005, case_001 |
| 3 | MET | Step 5: four `CLAIMS OK` lines. Step 6: `OK facts: ...` |
| 4 | MET | Step 7 `git status --porcelain` empty after commit 3, on `audit-T-AUD-397` |

## Decisions the task did not specify
- MW-008 now gives `CF-001`. The pins take that code. It is still a non-route, so both tests keep their meaning.
- The NEW test imports the real `PerceptionContradictionResult` from `comlab.core.perception_contradiction`. R2 asks
  for that object. It is a test-only import within the same lab, and the registry package imports nothing new.
- `_perception_guarded` checks `isinstance(pr, dict)` first, then `getattr`. For a dict, `getattr` would always
  return the default.
- The note and RESULT are committed as commit 3 so that step 7 prints nothing (criterion 4).
- `timeout 600` → `280` (the 5-minute command limit).

## Pre-existing changes preserved
None existed: the base `git status --porcelain` was empty.

## Rollback
On `audit-T-AUD-397`: `git revert` the three commits, or reset the branch to `0153b875` (task branch only).

## Remaining risks or uncertainties
- EXP-N002 and case_001 lose a correct `fault_family` (EF-001 → MF-002). EF-001's DEFINITIVE evidence is the
  guarded delta. Whether EF-001 should keep a different discriminator on deeply abnormal gas is a rule question,
  left to Cowork (out of scope here).
- The router lift for the P5 winners is T-AUD-398. No P5 case passes yet.

## Branch and log
```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-397
$ git -C C:/4DApp/repo log --oneline 0153b875..HEAD
(commit 3, note + RESULT)
a2d987d0 chore(T-AUD-397): register resync after perception guard (moved 54 comlab)
175d3e11 fix(T-AUD-397): guard-suppressed perception result resolves perception pids to None
```
