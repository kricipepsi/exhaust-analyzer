# T-AUD-851 progress note

## Baseline (First action, 2026-12-15T00:24:41Z)

- `git status --porcelain`: one line, `?? apps/wired/audit_tasks/progress_notes/T-AUD-843.md` (parallel row; left alone).
  It was gone at the Verification baseline run a minute later (the parallel row committed it).
- Branch `audit-T-AUD-fixes-20261211`. BASE = `d3bb544c`.
- Preconditions: `checked`, no `MISSING`.
- Verification on BASE:
  - Step 1: `REPRO D5 margin_pct=nan -> state=PASSED vs a rejected or non-PASSED state (...)`
  - Step 2: `603 passed in 5.85s` (the task says 599 at authoring; earlier rows on this branch added tests, e.g.
    `test_t_aud_675_d4.py`. 603 is the base count.)
  - Step 3: `284 passed in 37.72s`
  - Step 4: empty.

## Readiness

- (a) Starting state matches: branch and clean tree as expected; probe prints REPRO; suites green (603 / 284).
- (b) NEW test fails for the intended reason on BASE: `tests/test_t_aud_675_d5.py` 3 failed, 1 passed;
  each failure line `E       Failed: DID NOT RAISE ValueError` for `nan`, `inf`, `-inf`.
- (c) Independent expected value: `nan <= 0` and `nan <= 15` are both False in IEEE 754, so `classify_margin(nan)`
  returns PASSED; `inf` also returns PASSED; `-inf` returns CRITICAL_FAIL. After R1a all three raise `ValueError`.
  The test asserts exactly that.
- (d) No contradiction. R1a fixes reject-with-ValueError; the only caller (`data_fusion_sanitizer.py:111`) already
  lets the bad-MID `ValueError` propagate, so behaviour is the same for both bad inputs.
- (e) Teach-back: `evaluate_monitor` raises `ValueError` for a NaN or infinite `margin_pct`, next to its existing MID-key
  check. The decisive check is the probe ending in a `ValueError` traceback (no REPRO) and the NEW test passing.

## Assumptions worked past

- Placement: the check goes in `evaluate_monitor`, right after the MID-key `ValueError` (the convention R1a cites at
  line ~104), not in `classify_margin`. So it also rejects a non-finite margin on a monitor that classifies as
  MONITOR_ABORTED. Reason: R1a says "the way mode06_evaluator.py already rejects bad input"; bad input is rejected
  at entry, before classification. `classify_margin` has no caller outside this module.
- Step 2 base count is 603, not 599 (see Baseline).

## Signatures

- `evaluate_monitor(...) -> Mode06MonitorResult`: unchanged signature; new `Raises: ValueError` when `margin_pct`
  is not finite (`math.isfinite`).
- Rejected alternative: a new non-PASSED state (R1a: no wiki basis).

## Implementation

- `labs/dtclab/dtclab/core/mode06_evaluator.py`: `import math`; in `evaluate_monitor`, after the MID-key check,
  `if not math.isfinite(margin_pct): raise ValueError(...)` with a `# wiki: §7` comment; docstring `Raises:` extended.
  No new number, no new state.
- `labs/dtclab/tests/test_t_aud_675_d5.py` (NEW): `pytest.raises(ValueError)` for `nan`, `inf`, `-inf`; one guard
  case (`50.0` gives PASSED; it passes on BASE, as criterion 2 allows).
- Mutant: R1 reverted is the BASE module. The NEW test on BASE: `3 failed, 1 passed`, each failure
  `Failed: DID NOT RAISE ValueError`. (An in-process swap of the BASE module from `C:/4DApp/recheck/T-AUD-851/` failed
  on a circular import with `data_fusion_sanitizer`; the BASE red run is the mutant evidence.)
- R3: no existing test asserted the defect; no re-pin.

## VERIFICATION GATE

| step | command | after-state |
|---|---|---|
| 1 | probe `T-AUD-675/D5.py` `\| tail -1` | `ValueError: Non-finite Mode $06 margin nan for 'MID_01_TID_01'`; `grep -c REPRO` = `0` |
| 2 | dtclab pytest | `607 passed in 5.49s` (603 base + 4 NEW; no failed, no error) |
| 3 | apps/wired pytest | `284 passed in 35.51s` (unchanged) |
| 4 | `git status --porcelain` after commit 1 | only `?? apps/wired/audit_tasks/progress_notes/T-AUD-851.md` (this note, commit 2) |
| gate 1 | `py_compile`, `py -m ruff check`, `ruff --select S` on both .py | compiled; `All checks passed!` x2 |
| gate 2 | `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe <2 files>` | `0 errors, 0 warnings, 0 informations`, exit 0 |
| gate 3 | deployed-layout import of `wired.diagnose` | `import ok` |
| gate 5, 7 | `baseline.sh`, `isolation.py` | NOT RUN: not in this task's `### Verification ###`; change adds no import across labs |

Verdict: CLEAN.

## CODE REVIEW

- Scope: commit `6192f213` touches only the two R1/R2 paths. The diff is 6 lines in the module.
- Contracts: no new field or key. Anti-orphan: no new name (the only new reader is `math.isfinite`).
- Provenance: no numeric literal added; the check cites `# wiki: §7` (the tri-state is defined for finite margins).
- Boundaries: no cross-lab import. The only caller, `data_fusion_sanitizer.py:111`, already lets the MID-key
  `ValueError` propagate; a non-finite margin now propagates the same way (R1a).
- Tests: no network; parametrised over the three non-finite values R2 names.
- Findings: none blocking.

## Branch note

Between BASE `d3bb544c` and commit 1, two commits of other parties landed on the branch: `e631e64f` (T-AUD-843 note
and RESULT) and `27c23fdb` (Cowork ledger). They are not this row's commits.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to commit 1 | 2026-12-15T00:24:41Z | 2026-12-15T00:27:46Z | 3.1 | ABSENT |
