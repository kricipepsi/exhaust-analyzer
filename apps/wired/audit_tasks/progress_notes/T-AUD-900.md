# T-AUD-900 progress note

Task: `apps/wired/audit_tasks/T-AUD-900_logic_fix_power_loss_docstring_8cyl_900(1).md` (T-AUD-774 D9).

## Baseline

First action (`cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD`):
```
?? apps/wired/audit_tasks/progress_notes/T-AUD-889.blocker.json
?? apps/wired/audit_tasks/progress_notes/T-AUD-889.md
?? apps/wired/audit_tasks/results/RESULT_T-AUD-889.md
audit-T-AUD-fixes-20261211
2ae84331
```
BASE = `2ae84331`. The untracked lines belong to parallel row T-AUD-889.

Preconditions: `checked`, no `MISSING` line.

Verification on BASE:
- Step 1, run 1: `2 failed, 1282 passed, 5 skipped in 25.64s`. During this run a parallel row put
  `M labs/comlab/registry/integration_shim.py` and `?? labs/comlab/registry/tests/test_t_aud_672_d13.py` into the tree.
- Step 1, run 3 (`-rfE`, same command): `1284 passed, 5 skipped in 19.37s`. The 2 failures did not come back, so they
  were transient and came from a parallel row's in-progress edit, not from this row (this row had not edited anything yet).
- Step 2: the five lines above plus `?? labs/dtclab/tests/test_t_aud_675_d3.py` and `M labs/comlab/registry/integration_shim.py`
  (parallel rows).

Triage row (`audit/logic_20261213/triage/S5.md:36`): FIX; docstring at `:33` reads `11.7%`; code is right.
Code check: `estimate_kinetic_loss(3200, 5.1, 0.1, 1.25, 8)` -> `11.7`; the same call with 4 cylinders -> `23.3`.

## Readiness

(a) Starting state matches: branch `audit-T-AUD-fixes-20261211`, BASE `2ae84331`, `power_loss_analytics.py:33` reads
    `-> 11.6%`, and only parallel-row lines in status. The base count is 1284 passed, not the 1273 written in the task, because parallel rows added tests (soft STATE-MISMATCH).
(b) The new docstring test fails on BASE because line 33 reads `-> 11.6%`, not `-> 11.7%` (the failure line is under Red gate below).
(c) Independent value: 4-cyl raw loss 23.334 (rounded once at the end); 23.334 * 4 / 8 = 11.667 -> round(., 1) = 11.7. The code returns 11.7.
(d) There is no blocking contradiction. R2 says "module docstring", but the reference line is in the `PowerLossAnalytics`
    class docstring (soft, recorded in the blocker JSON); the test checks the class docstring.
(e) Teach-back: change one docstring line in `power_loss_analytics.py` from `11.6%` to `11.7%` and add a test that pins
    the 8-cyl reference value and the docstring text. The decisive check is that the docstring test fails on BASE and passes after the
    fix, with the comlab suite green.

## Assumptions worked past

- R2 "module docstring" is read as the `PowerLossAnalytics` class docstring. That is where the line is (`:33`). The module
  docstring (`:1-20`) has no reference cases. Recorded as a soft finding in `T-AUD-900.blocker.json`.
- The base count is 1284 passed, 5 skipped, not 1273. Parallel rows of the overnight batch added tests on this branch. Soft finding.
- Signature of the function the test calls: `PowerLossAnalytics.estimate_kinetic_loss(gas_hc: float, gas_o2: float, gas_co: float,
  lambda_chem: float, cylinder_count: int) -> float` (staticmethod, raises nothing for these inputs).

## Red gate

On BASE (new test, before the fix), `cd labs/comlab && pytest -q tests/test_t_aud_774_d9.py` -> `1 failed, 1 passed`:
```
E       AssertionError: assert '-> 11.7%' in '    8-cyl same chemistry                                         -> 11.6%'
```
The value case (`== 11.7`) passes on BASE because the code was already right (it is a guard case, which criterion 2 allows).

## Implementation

- `labs/comlab/comlab/analytics/power_loss_analytics.py:33`: `-> 11.6%` -> `-> 11.7%`. This is the only changed line. LF endings are kept.
- `labs/comlab/tests/test_t_aud_774_d9.py` (NEW): two tests (the value and the docstring line).
- Mutant (R1 reverted with sed and then restored): `1 failed, 1 passed`, and the docstring case fails. After the restore, `git diff --stat` shows the one-line change.
- Commit 1: `f65511f2 fix(T-AUD-900): ...`. The commit used a pathspec and holds only the two files.

## VERIFICATION GATE

| step | command | expected | observed |
|---|---|---|---|
| 1 | `(cd labs/comlab && PYTHONDONTWRITEBYTECODE=1 timeout -k 10 600 $PY -m pytest -p no:cacheprovider -q \| tail -1)` | base + 2 new, no failed/error | `1286 passed, 5 skipped in 16.58s` (base 1284 + 2) |
| 2 | `git status --porcelain` | no line for this row's files after its commits | after commit 2, only parallel-row lines remain (see RESULT) |
| red | new test on BASE | docstring case fails | `AssertionError: assert '-> 11.7%' in '...-> 11.6%'` |
| previous failure gone | same test after the fix | `2 passed` | is in the step 1 count; the mutant run shows the case is decisive |

The probe `audit/logic_20261213/probes/T-AUD-774/D9.py` was not run. It is not a Verification step, and it stays REPRO by design (R1).

## CODE REVIEW

| check | result |
|---|---|
| py_compile (both files) | `compiled` |
| `py -m ruff check` (both files) | `All checks passed!` |
| `py -m ruff check --select S` (source file) | `All checks passed!` (the test file is not checked: its asserts are S101 by design) |
| pyright 1.1.410 `--pythonpath` venv (both files) | `0 errors, 0 warnings, 0 informations` |
| diff review | `git show f65511f2 --stat`: 2 files, 17 insertions, 1 deletion. The source diff is the one docstring line. No code changed. |
| anti-orphan | no new field, key or function in production code |

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| whole session (precheck, implement, verify; one phase, plan: NONE) | 2026-12-15T23:15:01Z | 2026-12-15T23:19:10Z | 4 (`echo $(( ($(date -ud 2026-12-15T23:19:10Z +%s) - $(date -ud 2026-12-15T23:15:01Z +%s)) / 60 ))`) | ABSENT (no context meter is shown to the agent) |

Total: First action to finish-line clock read, 4 min. Budget 15 min; stop rule 60 min was not reached.
