# Result

## Status
completed

## Summary
Implemented T-AUD-1046: extracted `_c3_ef_gates(obs) -> dict[str, bool]` in `labs/comlab/registry/integration_shim.py` so each C3 Scenario-1 control-reference gate boosts only its named EF rule (`EF-001` for DLC signal-ground drop, `EF-002` for KOEO MAP-baro delta, `EF-003` for the processor gate), kept `_control_plausibility_state(obs)` delegating to `any(_c3_ef_gates(obs).values())`, added the four polarity/routing unit tests in `labs/comlab/registry/tests/test_t_aud_1046_c3_ef_gate_polarity.py`, and resynced the `comlab-code` audit register.

v7 accuracy (`apps/wired/v7/run_suite.py`):
- Base (`97aeb50e`): `Accuracy Cases: 120/274 passed (43.80%)`
- After: `Accuracy Cases: 123/274 passed (44.89%)`

Time:
| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-19T11:13:40Z | 2026-12-19T11:19:06Z | 5.4 | ABSENT |

## Files changed
- `labs/comlab/registry/integration_shim.py` (modified: R1)
- `labs/comlab/registry/tests/test_t_aud_1046_c3_ef_gate_polarity.py` (created: R3)
- `apps/wired/audit_tasks/codeaudit/candidates_comlab.csv` (modified: R2 resync)
- `apps/wired/audit_tasks/codeaudit/claims_comlab.csv` (modified: R2 resync)
- `apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` (modified: R2 resync)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1046.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1046.md` (created)

(`labs/comlab/registry/docs/case_library.html` was rewritten by pytest runs and restored with `git restore -- labs/comlab/registry/docs/case_library.html`.)

## Commands executed
- Baseline git/preconditions/`PYTHONPATH` check on `BASE` (`97aeb50e`, branch `agy/T-AUD-1046`)
- Baseline Verification steps 3–6 on `BASE`
- Red-gate Verification step 2 (`pytest registry/tests/test_t_aud_1046_c3_ef_gate_polarity.py`) on `BASE`
- R2 register resync: `C:/4DApp/.venv/Scripts/python.exe -I -B apps/wired/audit_tasks/codeaudit/resync_register.py --register comlab-code --base 4914015b --apply`
- Static checks: `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`
- Post-fix Verification steps 1–8

## Validation evidence
- Step 1 (`_c3_ef_gates` count in `labs/comlab/registry/integration_shim.py`): base `0` -> after `3`
- Step 2 (`registry/tests/test_t_aud_1046_c3_ef_gate_polarity.py`): base `4 failed in 0.47s` -> after `4 passed in 0.36s`
- Step 3 (`labs/comlab` pytest): base `1357 passed, 5 skipped in 10.69s` -> after `1361 passed, 5 skipped in 8.94s` (`case_library.html` restored)
- Step 4 (`apps/wired` pytest): base `342 passed in 71.67s (0:01:11)` -> after `342 passed in 69.72s (0:01:09)`
- Step 5 (`audit/recheck_20261213/probes_P1-P5/F-P3-2.py`): base `'fault_id': 'EF-001'` -> after `'fault_id': 'EF-002'`
- Step 6 (`apps/wired/v7/run_suite.py`): base `Accuracy Cases: 120/274 passed (43.80%)` -> after `Accuracy Cases: 123/274 passed (44.89%)`
- Step 7 (`check_code_claims.py --group comlab` & `extract_code_candidates.py --group comlab --coverage`): `CLAIMS OK group=comlab candidates 791 covered claims 843` and `COVERAGE OK code/comlab missing 0`
- R2 (`resync_register.py --register comlab-code --base 4914015b --apply`): `RESYNC comlab-code base=4914015b moved 57 changed 0 gone 0 claims re-keyed 44 crosscheck rows 29`

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Every Verification step (1–7) printed the exact after-state named in `### Verification ###`; Step 8 shows only the authorised uncommitted worktree paths (no commits per `.go.txt` lane rules). |
| 2 | MET | NEW cases (a)–(d) in `labs/comlab/registry/tests/test_t_aud_1046_c3_ef_gate_polarity.py` failed on `BASE` (`4 failed in 0.47s`) and passed after R1 (`4 passed in 0.36s`). |
| 3 | MET | Only paths named in `### Files to touch ###` (plus progress note and RESULT) were modified/created, verified by `git status --porcelain`. |

## Decisions the task did not specify
none

## Pre-existing changes preserved
None — the worktree started clean (`git status --porcelain` empty on `97aeb50e`).

## Rollback
In the worktree `C:\4DApp\.agy\T-AUD-1046`: `git restore -- labs/comlab/registry/integration_shim.py apps/wired/audit_tasks/codeaudit/candidates_comlab.csv apps/wired/audit_tasks/codeaudit/claims_comlab.csv apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` and remove the untracked test, progress note, and RESULT files.

## Remaining risks or uncertainties
None in scope. Pre-existing pyright error at untouched `labs/comlab/registry/integration_shim.py:1152` was left untouched per scope rules.
