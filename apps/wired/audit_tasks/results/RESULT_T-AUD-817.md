# Result

## Status
completed

## Summary
OV-001's `ect_c ge 108` row and OV-004's `ect_c gt 110` row are now `GATING`, so an rpm row alone fires no overheating rule. Probes T-AUD-776 D4 and D5 print `NOREPRO`. Three new router tests pin the behaviour and kill both mutants. The two structural tests are re-pinned per R3.

## Files changed
- `repo/labs/comlab/registry/rules/overheating.json`: two tier words, DEFINITIVE → GATING (R1).
- `repo/labs/comlab/registry/tests/test_overheating_rules.py`: two tests renamed and re-pinned to GATING (R3).
- `repo/labs/comlab/registry/tests/test_t_aud_776_d4_ov_ect_gating.py`: NEW, R2 (a)(b)(c).
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-817.md`, this RESULT (commit 2).

## Commands executed
- First action, Preconditions, and Verification 1-5 on BASE and after (see note).
- Red gate: `pytest -q tests/test_t_aud_776_d4_ov_ect_gating.py` on BASE.
- Mutants: each ect row reverted alone with `sed`, the new test file run, then restored.
- `cd labs/comlab && pytest -q` (comlab suite); `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`.

## Validation evidence
1. D4: base `REPRO D4 ECT 90 degC rpm 1200 -> OV-001 overheating 0.85 ...` → after `NOREPRO D4`.
2. D5: base `REPRO D5 ECT 90 degC rpm 850 -> sibling OV-004 0.7 (verdict CF-001) ...` → after `NOREPRO D5`.
3. Registry: base `730 passed, 5 skipped` → after `733 passed, 5 skipped in 4.23s` (no failed, no error).
4. `git checkout -- labs/comlab/registry/docs/case_library.html`: no output.
5. `git status --porcelain` after commit 2: only the T-AUD-810 parallel-row lines (`M labs/gaslab/gaslab/resolution.py`, `?? .../T-AUD-810.blocker.json`, `?? .../T-AUD-810.md`, `?? labs/gaslab/tests/unit/test_t_aud_673_d8_overwhelmed_variable_lambda.py`), left alone.
- Red gate on BASE: `assert 'OV-001' not in {'CF-002', 'MF-004', 'NF-001', 'OV-001'}` and `assert 'OV-004' not in {..., 'OV-004'}`, `2 failed, 1 passed`.
- Mutants: OV-001 row → `test_r2a` FAILED; OV-004 row → `test_r2b` FAILED.
- Comlab suite: `1170 passed, 5 skipped`. Ruff: clean; `--select S`: 3 × S101 (assert in pytest, same as the twin T-AUD-814 test). Pyright: `0 errors`.
- The previous decisive failure (OV-001 / OV-004 firing at ECT 90) is absent: probes NOREPRO, and tests (a)/(b) pass.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | Verification 1-5 outputs above |
| 2 | MET | red gate: (a) and (b) fail on BASE for the rpm-alone reason; (c) is the positive control and passes on BASE (R2 asks only (a) or (b) to fail on the mutant) |
| 3 | MET (with note) | `git diff eb3e2758..0963452f --stat` → the 3 code/test paths only. `git diff dcc445cf --stat` also lists Cowork's concurrent commits `e4c6589c`, `44f0b467`, `eb3e2758` (PROGRESS.md, wired P030x test, wiki 07) and the uncommitted T-AUD-810 `resolution.py`; none are mine |

## Decisions the task did not specify
- "fires" / "no OV-00x" = presence / absence in `diagnostics["scored_rules"]` of `RegistryV2Router.route_case_with_diagnostics`. This covers both the winner (D4) and sibling (D5) cases. The router is the same one the twin T-AUD-814 test uses.
- Payload: ECT from `obd_live_data.coolant_temp_c` and the freeze frame; rpm from `freeze_frame.engine_rpm` (the only `rpm` source in `_PID_DISPATCH`); NORMAL clean gas, no DTC.
- R2(c) passes on BASE: it is a positive control, not a red test. Criterion 2 is read as applying to (a) and (b).

## Pre-existing changes preserved
T-AUD-810 working-tree files (listed in Validation 5) untouched. Cowork's branch commits `e4c6589c`, `44f0b467`, `eb3e2758` untouched.

## Rollback
`git -C C:/4DApp/repo revert <commit-2> 0963452f` on `audit-T-AUD-fixes-20261211`.

## Remaining risks or uncertainties
- Claim registers and wiki audit CSVs that cite the OV ECT tier are not resynced (out of scope; Cowork's).
- Session context percentage is ABSENT (the session does not expose it).

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline dcc445cf..HEAD   (before the amend that added this block; the docs commit is re-hashed by it)
9c9363ce docs(T-AUD-817): progress note and RESULT
15b5acbc fix(T-AUD-810): Rule 7.6 lambda precondition removes only CATALYST_NOT_LIGHTING_OFF; OVERWHELMED kept when 2500 RPM reading meets its vector (T-AUD-673 D8)
0963452f fix(T-AUD-817): OV-001/OV-004 ECT rows GATING so rpm alone fires no overheating rule (T-AUD-776 D4/D5)
eb3e2758 ledger: T-AUD-822 accepted (score 4: wired pin + wiki fixed in review; Codex APPROVE); T-AUD-805 closed unaccepted (B69)
44f0b467 ledger: register T-AUD-921 (successor of 805, B69)
e4c6589c audit: T-AUD-822 review fix (Cowork): wired P030x pin and wiki 07 RULE_CAT_OVERRIDE follow the P0300-P0312 regex; spec omitted the wired suite
```
Commits of this row: `0963452f` (code/tests) and the docs commit at HEAD. `e4c6589c`, `44f0b467`, `eb3e2758` are Cowork's concurrent commits.
