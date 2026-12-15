# Result

## Status
completed

## Summary
FLAT_CAMSHAFT chemistry now gets the T-COMA-6 strict-support test (R1), and VL-001's LEAN_MIXTURE chemistry row is
GATING (R2). A single SUGGESTIVE trim row on clean gas no longer names EL-001 or LC-001, and VL-001 no longer fires
without lean chemistry. Five new tests (R3) and the renamed VL-001 pin (R4). The corpus diff equals P2. The register
and facts did not change, so there is no commit 2.

## Files changed
- `repo/labs/comlab/registry/integration_shim.py` (R1: condition line and docstring first line)
- `repo/labs/comlab/registry/rules/vacuum_leak.json` (R2: one tier value, line 12)
- `repo/labs/comlab/registry/tests/test_t_aud_590_clean_gas_support.py` (R3, new)
- `repo/labs/comlab/registry/tests/test_vacuum_leak_rules.py` (R4)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-590.md`, this RESULT (commit 3)

## Commands executed
- First action and Preconditions as written. BASE `6b3a9bb3`, BASE_RUN `20261212_122712`.
- Baseline Verification steps 1, 2, 5, 6.
- Red run of the new tests; `git apply C:/4DApp/recheck/T-AUD-590/variant.patch`; docstring and R4 edits.
- M1 and M2 by `sed`, each run once, then reverted.
- py_compile, `py -m ruff check`, `py -m ruff check --select S`, pyright, deployed-layout import.
- Verification steps 1-7; `resync_register.py --register comlab-code --base 6b3a9bb3` (dry run); `facts.py build`.

## Validation evidence
- Step 1: base `1079 passed, 5 skipped` -> `1084 passed, 5 skipped`. Step 2: `212 passed` (both runs).
- Step 3, failures by dimension (accuracy cases, 275), base -> after: fault_family 59 -> 57, fault_code 88 -> 85,
  state 1 -> 2, confidence 90 -> 87, perception_gap 66 -> 66, demotion_note_contains 5 -> 5. Accuracy passed 124 -> 127.
- Step 4 (`20261212_122712` vs `20261212_122914`):
  ```
  era2_016 VL-001 -> CF-002 0.8 FAIL -> FAIL
  era2_017 VL-001 -> CF-002 0.8 FAIL -> FAIL
  CSV-121 EL-001 -> CF-002 0.8 FAIL -> PASS
  CSV-122 EL-001 -> CF-002 0.8 FAIL -> PASS
  EXP-N025 CF-001 -> OPTIMAL_HEALTH 0.0 FAIL -> FAIL
  EXT-233 VL-001 -> CF-002 0.8 FAIL -> PASS
  compared 314
  ```
  **P2 held**: the same six cases, codes and outcomes; fault_family 59 -> 57 and fault_code 88 -> 85. No outcome
  PASS -> FAIL (the earlier decisive failure is gone: CSV-121, CSV-122 and EXT-233 now PASS). No parallel-row case moved.
- Per-case dimension changes: CSV-121, CSV-122, EXT-233 fault_family/fault_code/confidence FAIL -> PASS; EXP-N025
  fault_family PASS -> FAIL **and state PASS -> FAIL** (the second one is not in P2; see Remaining risks).
- Step 5: `CLAIMS OK` for comlab (745/795), gaslab (188/191), rest (406/447), vinlab (135/135).
- Step 6: `OK facts: 2079 facts, 3797 claims; ... CONFIRMED 449, DESIGN_PARAMETER 756, OPEN 175, PARTLY 699`.
- Step 7 before commit 3: only `?? apps/wired/audit_tasks/progress_notes/T-AUD-590.md`. No parallel-row files.
- R6 dry run: `moved 0 changed 0 gone 0 claims re-keyed 0 crosscheck rows 0 (dry run)`. No CHANGED or GONE line.
  `facts.py build` output is byte-identical (empty `git status`); no status count changed.
- Lint/type: ruff clean (both), pyright `0 errors, 0 warnings`, JSON loads, `from wired import diagnose` OK.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | base: (a) `0.901 is None`, (c) `0.85 is None` fail (and (b) `0.9 is None`); after: 5 passed; M1 fails (a), (b); M2 fails (c); steps 1-2 no failure |
| 2 | MET | `git diff 6b3a9bb3 --stat -- labs/comlab apps/wired/wired`: exactly the 4 named files |
| 3 | MET | Validation evidence above: all 6 cases, dimension counts before/after, P2 held |
| 4 | MET | step 5 four `CLAIMS OK`; step 6 `OK facts` |

## Decisions the task did not specify
- R1/R2 applied from `variant.patch` by `git apply` (identical text to the rulings); the docstring was edited by hand.
- M1 was reverted from a copy in `C:/4DApp/recheck/T-AUD-590/`; M2 by a line-12 `sed`. The diff was checked after.
- No `--apply` and no commit 2: the dry run reported no change and the facts build produced no diff.
- The new test names follow the neighbouring T-AUD-568 file's style.

## Pre-existing changes preserved
The tree was clean at the First action. Git-ignored `__pycache__`/`.ruff_cache` under `labs/comlab/registry` were left
as they are.

## Rollback
`git -C C:/4DApp/repo revert 0ae4cd68` (commit 1), plus the commit-3 note/RESULT.

## Remaining risks or uncertainties
- EXP-N025's `state` dimension also went PASS -> FAIL (state failures 1 -> 2). P2 names only its fault_family change.
  The outcome was already FAIL, so R7 does not apply. The cause is the same as fault_family: the verdict is now
  OPTIMAL_HEALTH. This case's missing GPF rule (P2452) is Cowork's.
- era2_016 and era2_017 now resolve CF-002 (still FAIL), as P2 expected; out of scope.

## Branch and log
```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C C:/4DApp/repo log --oneline 6b3a9bb3..HEAD
0ae4cd68 fix(T-AUD-590): strict support on FLAT_CAMSHAFT gas; VL-001 lean chemistry GATING
```
(Commit 3, holding the note and this RESULT, follows; its sha is in `git log`.)
