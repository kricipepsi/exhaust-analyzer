# Result

## Status
partial

All ruled code, test, register resync, UI, wired, v7, and probe gates pass; Verification step 2 (`labs/comlab`) has 1 failure (`registry/tests/test_t_aud_1116_shim_conditions_named.py::test_rule_files_name_their_shim_conditions`) because `labs/comlab/registry/rules/exhaust_leak.json` is not in `### Files to touch ###` and lacks `"shim_conditions": ["_CODE_ALONE_NOT_ENOUGH"]` on `EL-002`. Recorded as a soft `SCOPE` finding in `apps/wired/audit_tasks/progress_notes/T-AUD-1137.blocker.json` (`validate_blocker_record.py`: `OK`).

## Summary
Implemented R1 in `labs/comlab/registry/integration_shim.py`: added `_CODE_ALONE_NOT_ENOUGH: frozenset[str] = frozenset({"EL-002"})`, pure helper `_has_signal_evidence(rule: Rule, obs: _Observation) -> bool`, and an early `return None` in `_score_rule` when a rule in `_CODE_ALONE_NOT_ENOUGH` lacks satisfied chemistry or non-`absent_ok` OBD evidence. Added `labs/comlab/registry/tests/test_t_aud_1137_code_alone_not_enough.py` (Red gate: `2 failed, 2 passed` on `BASE`; after: `4 passed`) and resynced the comlab codeaudit register once (`gone 0` on all three registers). On `probe.py`, `r1137a` flips from `EL-002 0.80 banner=warning` to `OPTIMAL_HEALTH 0.00 ABST banner=info | The readings match no known fault or healthy pattern, but the ECU stored P2096`.

## Files changed
- `labs/comlab/registry/integration_shim.py` (modified: R1)
- `labs/comlab/registry/tests/test_t_aud_1137_code_alone_not_enough.py` (created: R-test)
- `apps/wired/audit_tasks/codeaudit/candidates_comlab.csv` (modified by step 5 only)
- `apps/wired/audit_tasks/codeaudit/claims_comlab.csv` (modified by step 5 only)
- `apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` (modified by step 5 only)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1137.md` (created)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1137.blocker.json` (created, header-authorised)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1137.md` (created)

## Commands executed
- First action, preconditions, `PYTHONPATH` check, and `probe.py` on `BASE` (`aad4b072`)
- Red gate: `pytest -p no:cacheprovider -q --tb=short registry/tests/test_t_aud_1137_code_alone_not_enough.py` on `BASE`
- Inner loop: `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`
- Verification steps 1, 2 (+ `git restore labs/comlab/registry/docs/case_library.html`), 3, 4, 5, 6, 7, 8, and 9
- `validate_blocker_record.py` on `apps/wired/audit_tasks/progress_notes/T-AUD-1137.blocker.json`

## Validation evidence
- **Red gate on `BASE` (`aad4b072`):** `2 failed, 2 passed in 0.44s` (NEW `P2096`/`P2098` failed with `winner_rule_id == 'EL-002'`; both PIN cases passed).
- **Probe base (P1 before):**
  - `shim: C:\4DApp/.agy/T-AUD-1137/labs\comlab\registry\integration_shim.py`
  - `healthy                        NF-001          0.93      banner=success | No fault found: clean combustion`
  - `r1137a                         EL-002          0.80      banner=warning | Exhaust leak between the two oxygen sensors`
- **Inner loop:** `py_compile` exit `0`; `ruff check` `All checks passed!` (exit `0`); `ruff check --select S` clean on `integration_shim.py` (8 `S101` assert findings in test file only); `pyright` 0 errors in touched lines (1 pre-existing `reportOperatorIssue` shifted to line 1409); 0 lines > 120 chars.
- **Step 1 (R-test, P2 after):** `4 passed in 0.37s` (exit `0`).
- **Step 2 (`labs/comlab`, P3):** `1 failed, 1698 passed, 5 skipped in 14.06s` (exit `1`); sole failure: `registry/tests/test_t_aud_1116_shim_conditions_named.py::test_rule_files_name_their_shim_conditions` (`Right contains 1 more item: {'EL-002': ['_CODE_ALONE_NOT_ENOUGH']}`). `case_library.html` restored.
- **Step 3 (`apps/wired`, P4):** `393 passed in 80.92s (0:01:20)` (exit `0`).
- **Step 4 (`v7/run_suite.py`, P5):** `Accuracy Cases: 128/270 passed (47.41%)` (exit `0`).
- **Step 5 (`resync_register.py`, single run):**
  - `RESYNC gaslab-code base=aad4b072301f57d886c57eddb7b85ee49a0590f3 moved 0 changed 0 gone 0 claims re-keyed 0 crosscheck rows 0`
  - `RESYNC comlab-code base=aad4b072301f57d886c57eddb7b85ee49a0590f3 moved 35 changed 0 gone 0 claims re-keyed 19 crosscheck rows 10`
  - `RESYNC rest-code base=aad4b072301f57d886c57eddb7b85ee49a0590f3 moved 0 changed 0 gone 0 claims re-keyed 0 crosscheck rows 0`
- **Step 6 (`test_t_aud_654_register_sweep.py`, P6):** `49 passed in 11.96s` (exit `0`).
- **Step 7 (`git status --porcelain`):** shows only `### Files to touch ###` paths plus `T-AUD-1137.blocker.json` (and this RESULT file).
- **Step 8 (`apps/ui`, P7):** `210 passed in 30.64s` (exit `0`).
- **Step 9 (`probe.py`, P1 after):**
  - `shim: C:\4DApp/.agy/T-AUD-1137/labs\comlab\registry\integration_shim.py`
  - `healthy                        NF-001          0.93      banner=success | No fault found: clean combustion`
  - `r1137a                         OPTIMAL_HEALTH  0.00 ABST banner=info | The readings match no known fault or healthy pattern, but the ECU stored P2096`
- **Blocker validator:** `OK   apps\wired\audit_tasks\progress_notes\T-AUD-1137.blocker.json` (`1 record(s), 0 failing`, exit `0`).

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | NOT MET | Steps 1, 3, 4, 5, 6, 7, 8, and 9 pass; Step 2 fails solely on `test_t_aud_1116_shim_conditions_named.py` (`1 failed, 1698 passed, 5 skipped`) because out-of-scope `labs/comlab/registry/rules/exhaust_leak.json` lacks `"shim_conditions": ["_CODE_ALONE_NOT_ENOUGH"]` on `EL-002`. |
| 2 | MET | `test_t_aud_1137_code_alone_not_enough.py`: `2 failed, 2 passed` on `BASE` (`aad4b072`) -> `4 passed in 0.37s` after. |
| 3 | MET | `git status --porcelain` contains only paths from `### Files to touch ###` plus header-authorised `T-AUD-1137.blocker.json`. |

## Decisions the task did not specify
- **Checking `not ev.absent_ok` inside `_has_signal_evidence`:** Matches the shim's T-AUD-923 convention (`_prune_attribution`, `_lone_weak_row`) so an `absent_ok` exclusion satisfied by a missing PID does not count as signal evidence. Identical on `EL-002` (which has no `absent_ok` row).
- **Chemistry PIN test assertion:** On `EXHAUST_AIR_LEAK` gas with `P2096` and no `o2_downstream`, `EL-001` (`0.951`) beats `EL-002` (`0.85` ceiling) in competition; the PIN test checks that `EL-002` appears in `diagnostics["scored_rules"]` rather than asserting it beats `EL-001`.
- **Leaving `exhaust_leak.json` untouched:** Out of scope per `### Files to touch ###`; recorded as a soft `SCOPE` finding in `T-AUD-1137.blocker.json` rather than editing out of scope or obfuscating `"EL-002"`.
- **Template `(MODIFY: R1/R2)`:** Only `R1 Code.` exists under `### Rulings that bind ###`.

## Pre-existing changes preserved
None (`git status --porcelain` was empty on `BASE` `aad4b072`).

## Rollback
No commits were made in this worktree (per lane override). Undo with `git restore` on modified paths and remove the created untracked files.

## Remaining risks or uncertainties
- Cowork must add `"shim_conditions": ["_CODE_ALONE_NOT_ENOUGH"]` to `EL-002` in `labs/comlab/registry/rules/exhaust_leak.json` on promote so `test_t_aud_1116_shim_conditions_named.py` (and full `labs/comlab` Step 2) goes green.
- (Git branch/log paste skipped per lane override `T-AUD-1137.go.txt`.)
