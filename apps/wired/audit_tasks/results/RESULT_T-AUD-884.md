# Result

## Status
completed

## Summary
The UI Mode $06 monitor widgets (`mon_id_*`, `mon_margin_*`, `mon_del_*`) now use a stable per-row id as their key, not the list index. After a row is deleted, the kept rows keep their own values. The ids are in a parallel session-state list (`monitor_row_ids`), fed by a counter (`monitor_next_row_id`). R1 asked for a `row_id` key in the monitor dict, but the probe compares the dicts by exact equality, so that form would keep the probe at REPRO. This is recorded as a soft CONTRADICTION in `progress_notes/T-AUD-884.blocker.json`. Probe `T-AUD-780/D4`: REPRO → `NOREPRO D4`. The `apps/ui` suite: 165 → 167 passed.

## Files changed
- `repo/apps/ui/app.py`: the R1 fix in the Mode $06 block (+11/-3).
- `repo/apps/ui/tests/test_t_aud_780_d4.py`: NEW. AppTest, decisive case `test_delete_first_row_keeps_second_row_values` and guard `test_delete_last_row_keeps_first_row_values`.
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-884.md`, `T-AUD-884.blocker.json` (the header authorises the blocker record), and this RESULT.

## Commands executed
- First action: `cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD`: clean, `audit-T-AUD-fixes-20261211`, `28666d97` (BASE).
- Preconditions loop: `checked`.
- Verification steps 1-3 on BASE and after the commit (output below).
- `pytest -q tests/test_t_aud_780_d4.py` on BASE (red) and after the fix (`2 passed`).
- Mutant: the new test against BASE `app.py` in `C:/4DApp/recheck/T-AUD-884/ui`.
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`, deployed-layout import of `wired.diagnose`.
- Blocker validator: `OK`.

## Validation evidence
| step | BASE `28666d97` | after `0ac512b8` |
|---|---|---|
| 1 probe | `REPRO D4 after deleting row #1 the rows are [{'monitor_id': 'MID_01_TID_01', 'margin_pct': -20.0}] vs [...MID_21_TID_01 30.0]` | `NOREPRO D4` |
| 2 `apps/ui` suite | `165 passed in 35.95s` | `167 passed in 34.63s` |
| 3 `git status --porcelain` | `?? .../progress_notes/T-AUD-871.md` (parallel row) | only parallel row T-AUD-890 (`T-AUD-890.md`, `T-AUD-890.blocker.json`), plus this row's note, blocker and RESULT before commit 2 |

The decisive NEW case on BASE: `E AssertionError: assert [('MID_01_TID_01', -20.0)] == [('MID_21_TID_01', 30.0)]`. The guard passes on BASE. The mutant (R1 reverted) gives the same failure line: `1 failed, 1 passed`.
Static: ruff `All checks passed!`; pyright `0 errors`. `ruff --select S` shows S110 at `app.py:153` (already in BASE) and S101 asserts in the test (the pytest idiom, also in sibling tests).

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | Step 1 `NOREPRO D4`. Step 2 `167 passed` = 165 + 2 NEW, no failed or error. Step 3 shows no line for this row's files after its commits (only parallel row T-AUD-890). |
| 2 | MET | The decisive case fails on BASE with the R1 reason (the kept row reads the deleted row's widget state). Failure line recorded in the note. |
| 3 | MET | `git show --stat 0ac512b8`: `apps/ui/app.py`, `apps/ui/tests/test_t_aud_780_d4.py` only. Commit 2 adds only the note, the blocker record and this RESULT. |

## Decisions the task did not specify
- The ids are kept outside the monitor dict, in `st.session_state.monitor_row_ids`, not as a dict `row_id` as R1 says. Reason: the probe (which I may not edit) does an exact dict comparison and would stay REPRO, and the `mode06_monitors` payload would get a key that no consumer reads. This is a soft CONTRADICTION finding in the blocker record. Cowork can move the id into the dict and change the probe if it prefers.
- The counter starts at 0, so the first rows keep the key names that the probe uses (`mon_id_0`, `mon_id_1`).
- The NEW test finds widgets by label, not by key. It also has a guard case (delete row #2).
- No R3 re-pin was needed.

## Pre-existing changes preserved
Parallel-row files were left alone and not staged: `progress_notes/T-AUD-871.md` (seen at the start; committed later by its row), and `progress_notes/T-AUD-890.md` and `T-AUD-890.blocker.json`. Parallel-row commits on the branch since BASE: 9c854b70, cff818e7, 5cf93421, ce1f73f6, a626717a, 17b4c8c4 (T-AUD-871/888/890).

## Rollback
On the task branch: `git -C C:/4DApp/repo revert 0ac512b8` (and the docs commit), or `git restore --source=28666d97 apps/ui/app.py` and remove the NEW test.

## Remaining risks or uncertainties
- R1's literal form (the id in the dict) was not followed. Cowork must decide whether to accept the parallel-list form.
- The S110 at `app.py:153` is pre-existing and outside scope.
- I did not run `baseline.sh` or `isolation.py`, because the task's Verification does not name them. The diff touches only `apps/ui`.

## Branch and log
```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C C:/4DApp/repo log --oneline 28666d97..HEAD   (this row: 0ac512b8 and the docs commit; others are parallel rows)
0ac512b8 fix(T-AUD-884): key Mode $06 monitor widgets on a stable row id (T-AUD-780 D4)
17b4c8c4 docs(T-AUD-888): progress note and RESULT
a626717a docs(T-AUD-871): progress note, blocker record and RESULT
ce1f73f6 fix(T-AUD-890): keep generic CoC lambda window when clamped window inverts (T-AUD-673 D17)
5cf93421 fix(T-AUD-888): symptom-prior boost applies load_state modifier under max_symptom_prior_weight (T-AUD-671 D15)
cff818e7 test(T-AUD-871): R3 re-pin test_t_aud_108_o2_dtc_ranking::test_o2_circuit_dtc_rows_exact SF-009 case to two-row form (new test_sf009_dtc_rows_exact)
9c854b70 fix(T-AUD-871): SF-009 abstains on heater DTC P0053 so SF-007 leads (T-AUD-776 D7)
```
The docs commit (commit 2) follows `0ac512b8` and holds this RESULT; its sha is in `git log` after it.
