# Result

## Status
completed

## Summary
When no power loss was computed, `kinetic_power_loss_pct` is now `None`, not a fabricated `0.0`. That covers a
will_not_start session with no gas (the shim's base `performance_analytics`) and a fatal-abort session
(`abort_incomplete`). The schema field is `float | None`. It stays required, with `ge=0.0, le=100.0`. The UI shows
`**Kinetic Power Loss:** \`N/A\`` for `None`. With gas present, the value is still 19.4 (probe D11 `NOREPRO`). No
existing test needed a re-pin (R5 unused).

## Files changed
Commit 1 `40a96fe0`:
- `repo/labs/comlab/comlab/schemas/response.py` (R1, line 128)
- `repo/labs/comlab/registry/integration_shim.py` (R2, line 1593)
- `repo/labs/comlab/comlab/core/lab_pipeline_aggregator.py` (R2, line 303)
- `repo/apps/ui/app.py` (R3, line 1083)
- `repo/labs/comlab/tests/unit/test_t_aud_922_absent_gas_power_loss.py` (NEW, R4 (a) and (b))

Commit 2: `repo/apps/wired/audit_tasks/progress_notes/T-AUD-922.md`, this file.

## Commands executed
- First action: `git status --porcelain && git branch --show-current && git rev-parse --short HEAD` gave an empty
  status, `audit-T-AUD-fixes-20261211` and `b22a64f5` (BASE).
- Preconditions loop: no `MISSING` line, then `1` and `checked`.
- Verification steps 1-5 on BASE and after the change (commands exactly as in the task).
- `pytest -q tests/unit/test_t_aud_922_absent_gas_power_loss.py` on BASE (red), after (green), and under the shim
  mutant.
- `pytest -q --co` in comlab, to account for the comlab test count.
- `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath ...` on the 5 files; import sanity;
  `audit/tools/isolation.py`.

## Validation evidence
| step | base | after |
|---|---|---|
| 1 D11 probe | `NOREPRO D11 observed=19.4 expected=19.4` | `NOREPRO D11 observed=19.4 expected=19.4` |
| 2 comlab | `1190 passed, 5 skipped` | `1198 passed, 5 skipped` (= 1190 + 6 from parallel commit `faff90be` `registry/tests/test_t_aud_775_d3_d6.py` + 2 NEW) |
| 3 wired | `296 passed` | `296 passed` |
| 4 ui | `157 passed` | `157 passed` |
| 5 status | empty | empty for this row's files after commit 2 |

- NEW tests on BASE: `2 failed`, each `AssertionError: assert 0.0 is None`. After: `2 passed`.
- Mutant (shim line 1593 back to `0.0`): `1 failed, 1 passed`. The failure is
  `test_will_not_start_without_gas_has_no_power_loss` (`assert 0.0 is None`).
- The previous decisive failure is gone: no `0.0` value for an absent or aborted computation, and the ui suite has no
  `NoneType.__format__` error.
- Import sanity: `import ok`. Isolation: `violations: 0`.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | Verification table above. Step 2 count explained by `pytest --co` (6 parallel + 2 NEW). |
| 2 | MET | NEW (a) on BASE: `AssertionError: assert 0.0 is None` (test line 34). |
| 3 | MET | `git show --stat 40a96fe0`: the 5 paths in Files to touch. Commit 2: the note and this RESULT. |

## Decisions the task did not specify
- R4 (b) input: `process()` with `enable_fatal_gates=True` and `mock_gas_lab.sample_invalid()` (ERR-ABORT-001). This
  path goes through `_build_fatal_incomplete_output` and then `abort_incomplete`, which is the R2 aggregator line. I
  chose the real rejection path over a direct `abort_incomplete` call.
- R4 (a) entry: `LabPipelineAggregator().process(request)`, the call at `apps/wired/wired/composition.py:255`.
- The type is written as `float | None`, as R1 says, not as `Optional[float]` like the neighbouring lines. The two are
  equivalent.

## Pre-existing changes preserved
None at start (`git status --porcelain` was empty). While I worked, parallel commits `faff90be`, `5fde1d0d` and
`798e6368` landed on the branch. They touch none of this row's files. I left them alone, and my commits sit on top of
them.

## Rollback
`git -C C:/4DApp/repo revert <commit-2> 40a96fe0` on `audit-T-AUD-fixes-20261211`.

## Remaining risks or uncertainties
- `PowerLossAnalytics.compute` with `gas_lab_output=None` still raises (probe T-AUD-774 D8). It is not reached here,
  because the router runs Stage D only when gas is present. It belongs to T-AUD-865.
- pyright reports 3 errors that are older than this change and not on any edited line (see the note, CODE REVIEW).
- Context use: ABSENT (no meter).

## Branch and log
Pasted at the finish line, below.
