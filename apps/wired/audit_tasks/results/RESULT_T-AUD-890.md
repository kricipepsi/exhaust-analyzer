# Result

## Status
partial

## Summary
The R1 fix and R2 test are done. `_coc_adjust_normal_bounds` now keeps the generic NORMAL_OPERATION λ window when the
separately clamped per-vehicle window would invert (`lo > hi`). The probe prints `NOREPRO D17` (it printed `REPRO D17` on
BASE). The R3 re-pin of the one existing test that pins the D17 defect is still owed. `impl_guard` denied the write: line
77 of the task has the scope entry `repo/labs/gaslab/tests` with no trailing `/`, and the guard reads it as a single
file, not a directory. Soft SCOPE record: `progress_notes/T-AUD-890.blocker.json` (validator `OK`). The exact re-pin is
in the progress note under `## Blocked`.

## Files changed
- `labs/gaslab/gaslab/rule_engine.py`: the override is now inside `if lo <= hi:` (commit `ce1f73f6`).
- `labs/gaslab/tests/test_t_aud_673_d17.py`: NEW, 3 tests (commit `ce1f73f6`).
- `apps/wired/audit_tasks/progress_notes/T-AUD-890.md`, `.blocker.json`, and this RESULT (commit 2).
- R3 re-pins: none made. The owed re-pin is `tests/unit/test_rule_engine.py::test_coc_lambda_clamped_to_sane_floor_ceiling`.

## Commands executed
- First action, Preconditions (`checked`), and Verification steps 1-3 on BASE and after the fix.
- `pytest -q tests/test_t_aud_673_d17.py` before the fix (red) and after it (green), plus a mutant run with the BASE
  `rule_engine.py` checked out and then restored.
- `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on
  both `.py` files. Import sanity check. `audit/tools/isolation.py`. The blocker validator.

## Validation evidence
- Step 1: base `REPRO D17 adjusted_lambda=[0.9, 0.805] (min > max) ...`; after `NOREPRO D17`.
- Step 2: base `419 passed, 1 skipped, 4 deselected`; after
  `1 failed, 421 passed, 1 skipped, 4 deselected`. The only failure is
  `FAILED tests/unit/test_rule_engine.py::test_coc_lambda_clamped_to_sane_floor_ceiling`, which is the D17 pin.
- NEW test red on BASE: `E assert 0.9 <= 0.805`, `E assert 1.995 <= 1.15` (`2 failed, 1 passed`). After the fix: 3
  passed. Mutant (BASE `rule_engine.py`): `2 failed, 1 passed`.
- ruff and ruff -S: `All checks passed!`. pyright: `0 errors, 0 warnings, 0 informations`. Import sanity: `import ok`.
  isolation: `violations: 0`. `baseline.sh`: NOT RUN (not in this task's Verification).
- Step 3 (after commit 2): only parallel-row lines, for `progress_notes/T-AUD-884.md` and `T-AUD-884.blocker.json`
  (T-AUD-884 is in the batch). I left them alone.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | NOT MET | Steps 1 and 3 print their after-states. Step 2 still shows `1 failed`, the R3 pin the guard blocked. |
| 2 | MET | The NEW test fails on BASE with `assert 0.9 <= 0.805` and `assert 1.995 <= 1.15`, which is the R1 inversion. |
| 3 | MET | `git show --stat ce1f73f6`: only `rule_engine.py` and `test_t_aud_673_d17.py`. Commit 2 holds only the note, the blocker record and the RESULT. |

## Decisions the task did not specify
- When `lo == hi` (for example v112=0.895), the override still applies. R1 names only `lo > hi`.
- The NEW test uses the ontology's NORMAL_OPERATION signature (`{min 0.97, max 1.03}`) as "the generic window", the same
  one the probe uses.
- The NEW test is at `labs/gaslab/tests/` as the task names, not under `tests/unit/` with its siblings.
- `T-AUD-890.blocker.json` goes into commit 2 with the note. The header authorises the write, and committing it keeps
  `git status` clean for this row.

## Pre-existing changes preserved
Untracked files from parallel rows were left untouched: `apps/ui/tests/test_t_aud_780_d4.py` and
`progress_notes/T-AUD-871.md` at baseline (later committed by those rows), and `progress_notes/T-AUD-884.md` and
`.blocker.json` now.

## Rollback
`git -C repo revert ce1f73f6` (the fix and the test), and revert the docs commit if wanted. Never reset the shared branch.

## Remaining risks or uncertainties
- Verification step 2 stays red until the R3 re-pin lands. That needs either Cowork to apply it, or a redispatch with
  the scope entry written as `repo/labs/gaslab/tests/`.
- Parallel rows commit on the same branch, so `<base>..HEAD` also contains their commits. Only `ce1f73f6` and the docs
  commit belong to this row.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 28666d97..HEAD   (at RESULT time, before commit 2)
0ac512b8 fix(T-AUD-884): key Mode $06 monitor widgets on a stable row id (T-AUD-780 D4)
17b4c8c4 docs(T-AUD-888): progress note and RESULT
a626717a docs(T-AUD-871): progress note, blocker record and RESULT
ce1f73f6 fix(T-AUD-890): keep generic CoC lambda window when clamped window inverts (T-AUD-673 D17)
5cf93421 fix(T-AUD-888): symptom-prior boost applies load_state modifier under max_symptom_prior_weight (T-AUD-671 D15)
cff818e7 test(T-AUD-871): R3 re-pin test_t_aud_108_o2_dtc_ranking::test_o2_circuit_dtc_rows_exact SF-009 case to two-row form (new test_sf009_dtc_rows_exact)
9c854b70 fix(T-AUD-871): SF-009 abstains on heater DTC P0053 so SF-007 leads (T-AUD-776 D7)
```
