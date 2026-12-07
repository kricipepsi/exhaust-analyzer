# Result

## Status
completed. All edits R1-R4 are made and committed. Criteria 1-4 are MET. Criterion 5 prints `2`, not `1`: R3 forces a
second added line. See `## Criteria`.

## Summary
`FaultAtlasRouter.route()` now always runs the v2 registry block. The `use_v2_registry` argument (router and aggregator)
and the `USE_V2_REGISTRY` env switch are gone. The v1 tail of `route()` and `_sentinel_echo_audit` are deleted. The
imports that became unused are removed. The tests no longer pass the flag. The 3 tests whose only subject was the flag
are deleted. The suites print 510/193/79 passed. The corpus does not move (`changed 0 of 314`).

Two soft precheck findings are in `progress_notes/T-AUD-148.blocker.json` (validator `OK`, `stopped: false`):
- STATE-MISMATCH: P1 is 33 lines, not 32.
- CONTRADICTION: criterion 1 vs R4 on the docstring line `test_fault_atlas_router_v2.py:92`.
I reworded that one line.

Branch and log:
```
$ git -C repo branch --show-current
fix/T-AUD-148
$ git -C repo log --oneline 02084510..HEAD
7753c074 refactor(T-AUD-148): retire use_v2_registry switch and route() v1 tail
```
(Base `02084510` = branch tip at dispatch, "Author T-AUD-148 ..."; the local ref `fix/T-AUD-161` does not exist,
`git rev-parse fix/T-AUD-161` → `fatal: Needed a single revision`.)

## Files changed
Commit `7753c074` (11 files, +219 −526):
- `labs/comlab/comlab/core/fault_atlas_router.py` (2416 → 2187 lines)
- `labs/comlab/comlab/core/lab_pipeline_aggregator.py`
- `labs/comlab/tests/unit/test_fault_atlas_router_registry_select.py` (deleted)
- `labs/comlab/tests/unit/test_fault_atlas_router_v2.py`, `test_differential_surfacing.py`, `test_symptom_prior.py`,
  `test_router_spans.py`, `test_abstain_margin_002.py`, `test_abstain_family_margin.py`, `test_abstain_emit.py`
- `labs/comlab/tests/e2e/test_delta_router_wiring.py`

Uncommitted (per the task): `apps/wired/audit_tasks/progress_notes/T-AUD-148.md`,
`progress_notes/T-AUD-148.blocker.json`, this RESULT. Run-time write: `C:/4DApp/recheck/T-AUD-148/after.json`.

## Commands executed
- First action, preconditions, and verification steps 1 and 2 before the edit; step 4 before the edit, as a control.
- Edits: Python scripts that assert each anchor line before they edit (router R1/R3, aggregator R2, v2 test file).
  `sed` for the one-line test call sites. `git rm` for the deleted test file.
- Verification steps 1-5 as written in the task, from `C:/4DApp/repo`.
- Gates: `py -m ruff check --select S`; `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` (before, via
  `git stash`, and after); the deployed-layout import `from wired import diagnose`.
- `git add <11 explicit paths>`; `git -c user.name=Claude -c user.email=noreply@anthropic.com commit`.

## Validation evidence
| step | before edit | after edit |
|---|---|---|
| 1 | 33 lines | no output |
| 2 | `513 passed` / `193 passed` / `79 passed` | `510 passed in 9.43s` / `193 passed in 8.55s` / `79 passed in 5.78s` |
| 3 | — | `All checks passed!` |
| 4 | `changed 0 of 314` / `family accuracy 223 of 314 (before 223)` / `gained 0 lost 0` (control) | `changed 0 of 314` / `family accuracy 223 of 314 (before 223)` / `gained 0 lost 0` |
| 5 | — | `2`: `+from typing import Any, Literal, TypedDict, cast` (R3) and the R1 docstring line |
| status | empty | `?? progress_notes/T-AUD-148.blocker.json`, `?? progress_notes/T-AUD-148.md` (+ this RESULT) |

Previous decisive failure absent: step 1 no longer prints the 33 flag lines. The 3 flag-only tests are gone
(513 → 510), and no other test changed colour (no `failed`, `error` or `skipped` in the step 2 lines).
pyright: `4 errors` before and `4 errors` after. They are the same 4 `reportOptionalMemberAccess` errors in v1 code
that this row did not touch. Import check: `import ok`.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | step 1 prints nothing |
| 2 | MET | `510 passed` / `193 passed` / `79 passed`; no failed/error/skipped |
| 3 | MET | `All checks passed!` |
| 4 | MET | `changed 0 of 314`, `family accuracy 223 of 314 (before 223)`, `gained 0 lost 0` |
| 5 | NOT MET (as pinned) | Step 5 prints `2`, not `1`. The second line is `from typing import Any, Literal, TypedDict, cast`. R3 forces it: after R1, `UserInputEchoAudit` (the only import under `if TYPE_CHECKING:`) is F401; deleting it empties the block; then `TYPE_CHECKING` is F401. Ruff's own fix inserts `pass`, which is also a `+` line, so no R3-compliant tree that passes step 3 gives `1`. The pin was simulated on R1 alone (criterion 5's own text). The criterion's intent holds: every v2 block line changed by indentation only (`-w` hunks: imports, 610, 639, 1964-1977, the deleted tail). |

## Decisions the task did not specify
- Test docstring `test_fault_atlas_router_v2.py:92` reworded to `"""Router's ``route()`` delegates to the shim.`
  (criterion 1 vs R4; soft, in the blocker record).
- Deleted the now-empty `if TYPE_CHECKING:` block and the `TYPE_CHECKING` name (the R3 chain; I chose this over
  ruff's `pass` fix, which leaves a dead block).
- Aggregator: deleted the blank docstring line before the removed `*use_v2_registry*` paragraph.
- Deleted `test_default_is_v2` together with the two blank lines that came before it, so the file ends after the
  previous test.
- Diff base for the log is `02084510` (the local `fix/T-AUD-161` ref does not exist).

## Pre-existing changes preserved
None existed: `git status --porcelain` was empty at the First action.

## Rollback
`git -C C:/4DApp/repo reset --hard 02084510` on `fix/T-AUD-148` only (or `git revert 7753c074`). Never on `main`.

## Remaining risks or uncertainties
- Audit probes outside the step 2 population still use the removed flag and will fail if run:
  - `audit/scratch/C1/test_c1_stage_a.py:97` (`aggregator(use_v2_registry=False)`)
  - `audit/scratch/P4/probes/test_p4_tag_lift_probe.py:21` (`use_v2_registry=False`)
  - `audit/scratch/C4/reader_census.py:21` (looks for the `_use_v2_registry` `if` in `route()`)
  They were not run, and they are not in this row's write scope.
- `apps/wired/fl_tasks/score_v3_yardstick.py` and `apps/wired/v7/tests/test_resolution_diff.py` still record the
  `USE_V2_REGISTRY` env key. These are T-AUD-149/150 territory; they were not run.
- `execute_triage_loop` and the v1 helpers are now unreachable from `route()` (T-AUD-163).

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck | 2026-12-07T00:36:45Z | 2026-12-07T00:38:32Z | 1.8 (107 s) | ABSENT |
| implement + verification | 2026-12-07T00:38:32Z | 2026-12-07T00:42:06Z | 3.6 (214 s) | ABSENT |
| note + RESULT | 2026-12-07T00:42:06Z | 2026-12-07T00:42:57Z | 0.9 (51 s) | ABSENT |
