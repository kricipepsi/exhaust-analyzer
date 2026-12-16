# T-AUD-892 progress note

Task: `repo/apps/wired/audit_tasks/T-AUD-892_logic_fix_bucketing_load_log_gated_892(1).md` (plan: NONE).
Defect: T-AUD-674 D17 (`audit/logic_20261213/triage/S5.md:27`).

## Baseline (First action, Preconditions, Verification on BASE)

```
$ cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD
 M labs/comlab/comlab/analytics/delta_engine.py
?? apps/wired/audit_tasks/progress_notes/T-AUD-889.blocker.json
?? apps/wired/audit_tasks/progress_notes/T-AUD-889.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-894.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-899.md
?? apps/wired/audit_tasks/results/RESULT_T-AUD-889.md
?? labs/comlab/tests/test_t_aud_774_d6.py
audit-T-AUD-fixes-20261211
b4f13336
```
BASE = `b4f13336`. The status lines are files of parallel rows (T-AUD-889, 894, 899 and a comlab row); none is in this
row's scope. Preconditions: `checked`, no `MISSING`.

- Step 1 (probe): `REPRO D17 absent_load->bucket=STABILIZED_IDLE,log=['bucket_load_out_of_band: STABILIZED_IDLE'] vs no bucket_load_out_of_band log when load is absent`
- Step 2 (obdlab suite): `662 passed in 4.68s`

## Readiness challenge

(a) Starting state matches: branch `audit-T-AUD-fixes-20261211`, BASE `b4f13336`, only parallel-row files dirty;
    `logger.info("bucket_load_out_of_band"...)` sits at `state_bucketing.py:87`, before `if load_present:` at `:88`;
    the stale comment "sort by priority desc" is at `:64` (task says "near :61" and "near :81-88").
(b) The new test fails on BASE because the log line runs before the `load_present` test (recorded below).
(c) Independent expected value: `{"engine_rpm": 800, "coolant_temp_c": 90.0}` gives no load, so the STABILIZED_IDLE
    rule (load < 30) fails; the RPM-only pass matches 800 rpm in the default 650–900 band and returns
    STABILIZED_IDLE. After the fix, no `bucket_load_out_of_band` record; the bucket stays STABILIZED_IDLE.
(d) No contradiction. R3 applies: `tests/unit/test_t_aud_691_idle_load.py:50` asserts the defect (log present when
    load is absent); it is re-pinned in a separate commit.
(e) Teach-back: move the `bucket_load_out_of_band` log inside the `if load_present:` branch and fix the sort comment
    to "ascending". The decisive check is the new test: an RPM-only match with no load gives STABILIZED_IDLE and no
    `bucket_load_out_of_band` record, and the probe prints `NOREPRO D17`.

## Assumptions worked past

- Line anchors differ by 3 lines from the task ("near :61" → `:64`, "near :81-88" → `:84-90`). The task says "near";
  the literals match. Not a stop.
- SCOPE (soft, R3): `test_idle_rpm_with_absent_load_keeps_stabilized_idle` in
  `labs/obdlab/tests/unit/test_t_aud_691_idle_load.py` asserted `"bucket_load_out_of_band" in caplog.text` for absent
  load, which is the D17 defect. Re-pinned to `not in` in its own commit.

## Red gate (new test on BASE)

`cd labs/obdlab && pytest -q tests/test_t_aud_674_d17.py` on BASE: `2 failed, 1 passed`. Failure line (both
parametrised decisive cases): `E       assert not True` at
`assert not any("bucket_load_out_of_band" in r.getMessage() for r in caplog.records)`, after
`assert bucket == RpmStateBucket.STABILIZED_IDLE` passed. That is the R1 cause: the log ran before `if load_present:`.
The guard case (load 80 % gives OFF_TEST_POINT and logs) passed on BASE, as allowed.

Mutant (R1 reverted with `git restore`, then reapplied with `git apply` of the saved diff in
`C:/4DApp/recheck/T-AUD-892/r1.patch`): reverted `2 failed, 1 passed`; reapplied `3 passed`.

## VERIFICATION GATE

| step | command | base | after |
|---|---|---|---|
| 1 | `$PY -X utf8 -I -B audit/logic_20261213/probes/T-AUD-674/D17.py \| tail -1` | `REPRO D17 absent_load->bucket=STABILIZED_IDLE,...` | `NOREPRO D17` |
| 2 | `(cd labs/obdlab && pytest -p no:cacheprovider -q \| tail -1)` | `662 passed in 4.68s` | `665 passed in 3.29s` (662 + 3 new; no failed, no error) |
| 3 | `git status --porcelain` | parallel-row files only | no line for this row's code/test files; remaining lines are parallel rows (T-AUD-889 files, T-AUD-899, T-AUD-911 notes, `PROGRESS.md`) and this row's note/RESULT until commit 2 |

Other gates: `py_compile` OK; `py -m ruff check` (3 files) `All checks passed!`; `ruff --select S` on
`state_bucketing.py` `All checks passed!` (S101 hits only on pytest `assert`s in test files);
`pyright` (3 files) `0 errors, 0 warnings, 0 informations`; import sanity `from wired import diagnose` → `import ok`.
`baseline.sh` and `isolation.py`: NOT RUN (not in the task's Verification; the change is within one OBDLab function).

## CODE REVIEW

- `state_bucketing.py`: two lines moved/changed. The log call now sits inside `if load_present:`; the return values
  are unchanged for every input. The comment at `:64` now says "ascending, then document order", which matches the
  `sorted(..., key=priority)` at `:70` and the comment at `:69`. No new number, no new key.
- `test_t_aud_674_d17.py`: decisive case (load omitted and load `None`) and guard case (load present, out of band).
- R3 re-pin: `tests/unit/test_t_aud_691_idle_load.py::test_idle_rpm_with_absent_load_keeps_stabilized_idle` line 50,
  `in` → `not in`. It asserted the D17 defect. Separate commit `245273f1`. Soft SCOPE finding.
- Other `bucket_load_out_of_band` asserts (`test_state_bucketing.py:89`, `test_t_aud_691_idle_load.py:32,77`) are
  load-present cases and pass unchanged.
- Findings: none open.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement + verify | 2026-12-15T23:11:20Z | 2026-12-15T23:14:30Z | 3 | ABSENT (no context meter in this session) |
