# T-AUD-884 progress note (T-AUD-780 D4: Mode $06 stable row keys)

## Baseline (BASE `28666d97`, branch `audit-T-AUD-fixes-20261211`)

First action: `git status --porcelain` showed nothing at start; `audit-T-AUD-fixes-20261211`; `28666d97`.
Preconditions: `checked`, no `MISSING` line.

Verification on BASE:
1. `REPRO D4 after deleting row #1 the rows are [{'monitor_id': 'MID_01_TID_01', 'margin_pct': -20.0}] vs [{'monitor_id': 'MID_21_TID_01', 'margin_pct': 30.0}]`
2. `165 passed in 35.95s`
3. `?? apps/wired/audit_tasks/progress_notes/T-AUD-871.md` (parallel row T-AUD-871; left alone)

NEW test on BASE (`pytest -q tests/test_t_aud_780_d4.py` from `apps/ui`): `1 failed, 1 passed`. Failure line:
`E       AssertionError: assert [('MID_01_TID_01', -20.0)] == [('MID_21_TID_01', 30.0)]`
(decisive case `test_delete_first_row_keeps_second_row_values`; the guard `test_delete_last_row_keeps_first_row_values` passes on BASE).

## Readiness

(a) Starting state matches the task: clean tree except the parallel row T-AUD-871 note, branch and sha recorded above, probe REPRO, suite 165 passed.
(b) The NEW test fails for the intended reason: after deleting row #1 the kept row shows the deleted row's values (`MID_01_TID_01 -20.0`), because the widgets are keyed on the list index.
(c) Independently derived expected value: pop(0) on `[MID_01 -20.0, MID_21 30.0]` leaves `[MID_21_TID_01 30.0]`; the test and the probe both compare to `[("MID_21_TID_01", 30.0)]` / `[{"monitor_id": "MID_21_TID_01", "margin_pct": 30.0}]`.
(d) One contradiction, soft, worked past (see `T-AUD-884.blocker.json`): R1 puts `row_id` in the monitor dict, but the probe compares the dicts by exact equality with two keys only. Nothing else prevents implementation.
(e) Teach-back: key the three Mode $06 row widgets on a stable per-row id instead of the list index, so that a delete does not shift widget state onto the kept rows. The decisive check is the probe printing `NOREPRO D4` and the NEW AppTest case showing `MID_21_TID_01 30.0` after deleting row #1.

## Assumptions worked past

- R1 vs probe (CONTRADICTION, soft): the row ids live in a parallel list `st.session_state.monitor_row_ids`, fed by the counter `st.session_state.monitor_next_row_id`, not in the monitor dict. The dicts, and so the `mode06_monitors` payload, keep only `monitor_id` and `margin_pct`. Rejected approach: `row_id` in the dict (keeps the probe at REPRO and adds a payload key with no consumer).
- The counter starts at 0, so the first rows of a session keep the keys `mon_id_0`, `mon_id_1` (the probe's key names).
- The NEW test finds widgets by their visible labels (`Monitor ID #n`, `Margin (%) #n`, `🗑️`), not by key, so it does not depend on the key scheme.

## Design

- No new function. In the Mode $06 block of `apps/ui/app.py`: before the loop, extend `monitor_row_ids` with fresh counter values until it is as long as `monitors` (a row without an id gets one on first render). In the loop, `rid = monitor_row_ids[i]`; keys `mon_id_{rid}`, `mon_margin_{rid}`, `mon_del_{rid}`; labels stay `#{i+1}`. Delete pops index `i` from both lists. Add appends to `monitors` only; the next render assigns the id.
- Boundary cases: empty list (no ids, loop does nothing); session from before the fix (ids list absent, created on first render); ids list longer than monitors cannot happen (both popped together; append only to monitors).

## VERIFICATION GATE

Run from `C:/4DApp/repo` after commit `0ac512b8`:
1. Probe `audit/logic_20261213/probes/T-AUD-780/D4.py`: `NOREPRO D4` (base: `REPRO D4 ...`).
2. `apps/ui` suite: `167 passed in 34.63s` (base 165 + 2 NEW; no `failed`, no `error`; no R3 re-pin needed).
3. `git status --porcelain`: only this note, its `.blocker.json`, and the parallel row T-AUD-890's note and `.blocker.json`.

Static gates on `apps/ui/app.py` and `apps/ui/tests/test_t_aud_780_d4.py`:
- `py_compile`: ok. `py -m ruff check`: `All checks passed!`.
- `py -m ruff check --select S`: 6 findings, none caused by this row: S110 `app.py:153` (already in BASE, `ruff --select S` on BASE `app.py` gives `Found 1 error`), and 5 × S101 `assert` in the NEW test (the pytest idiom; sibling `test_t_aud_780_d2.py` also gives S101).
- `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`: `0 errors, 0 warnings, 0 informations` (after I widened the `_shown` return annotation to `list[tuple[object, object]]`).
- Deployed-layout import: `import-ok`.
- Mutant (R1 reverted): a copy of `apps/ui` in `C:/4DApp/recheck/T-AUD-884/ui` with BASE `app.py`, final test file: `1 failed, 1 passed`, `E AssertionError: assert [('MID_01_TID_01', -20.0)] == [('MID_21_TID_01', 30.0)]`.
- Anti-orphan: `monitor_row_ids` and `monitor_next_row_id` are session-state keys. They are written and read in the same Mode $06 block (the id list is read for the widget keys and popped on delete). No new payload field.
- Not run: `audit/tools/baseline.sh` and `isolation.py` (the task's Verification does not name them; the diff touches only the UI and adds no lab import).

## CODE REVIEW

- Scope: the diff is the Mode $06 block of `apps/ui/app.py` (+11/-3) and the NEW test. No other line changed.
- Contracts: the `mode06_monitors` payload is unchanged (the dicts keep `monitor_id` and `margin_pct` only).
- Provenance: no new domain number. The counter start `0` is not a domain value.
- Behaviour: labels stay `#{i+1}`. Delete pops the dict and its id at the same index. Add appends to `monitors`, and the next render assigns the next counter value. Deleted ids are not reused, so a new row never inherits stale widget state.
- Verdict: CLEAN.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck, baseline, implement, verify | 2026-12-15T22:57:56Z | 2026-12-15T23:03:36Z | 5 | ABSENT |
