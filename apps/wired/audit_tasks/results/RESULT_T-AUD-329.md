# Result

## Status
partial

R1-R5 are implemented and committed. One gate is red: Verification step 2 shows `1 failed, 255 passed`. The failure
is a count pin (`len(_OBD_RAW_RANGES) == 31`) in `apps/wired/tests/test_t_aud_4s_raw_obd_checked.py`. That file is
outside `### Files to touch ###`. Soft finding: `apps/wired/audit_tasks/progress_notes/T-AUD-329.blocker.json`.

## Summary
The C5 FUEL_DELIVERY_SHORTFALL branch in `_lean_root_cause_state` now fires on `w_lambda > 1.05 and pressure < 0.75 *
desired`, and only when the new input `fuel_rail_pressure_desired_load_kpa` is present. The old `is_port`, 280.0,
1000.0 and 12000.0 code is removed. The new input flows from the UI form (app.py) through the payload loop
(ui_payload.py), the composition range check and pass-through, and the ingestion schema to the shim key map. The R3
help strings are set. The R4 tests now have desired values, and the R5 tests are new.

## Files changed
- `labs/comlab/registry/integration_shim.py` (R1 gate, R2 key map)
- `labs/comlab/comlab/schemas/ingestion.py` (R2 field)
- `apps/wired/wired/composition.py` (R2 range + pass-through)
- `apps/ui/ui_payload.py` (R2 loop, R3 help strings)
- `apps/ui/app.py` (R2 default, number_input, payload entry)
- `apps/wired/v7/tests/test_c5_lean_root_cause.py`, `apps/wired/v7/tests/test_c4_signal_commit.py`,
  `apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py` (R4)
- `apps/wired/v7/tests/test_t_aud_329_fuel_rail_relative.py` (NEW, R5, 7 tests)
- `apps/ui/tests/test_t_aud_329_field_help.py` (NEW, R5 FIELD_HELP checks, 2 tests)
- `apps/wired/audit_tasks/progress_notes/T-AUD-329.md`, `.blocker.json`, this RESULT

## Commands executed
First action, Preconditions, Verification steps 1-5 on the base (P1) and after; red gate on the new tests; py_compile,
`py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`
(base vs after, via `git stash`); import sanity; `audit/tools/isolation.py`; blocker validator. See the progress note.

## Validation evidence
- P1 (base 78f44f81): comlab `980 passed, 5 skipped`; wired `249 passed`; UI `136 passed`. These match the task.
- Red gate: the R5 wired file shows `7 failed`; the UI field-help file shows `2 failed`.
- After: step 1 `980 passed, 5 skipped`; step 2 `1 failed, 255 passed`
  (`test_t_aud_4s_raw_obd_checked.py::test_run_obdlab_accepts_every_range_edge`, `assert 32 == 31`); step 3
  `138 passed`; step 4 `7 passed`; step 5 `0`.
- Lint gates: ruff and pyright findings are identical to the base. Import sanity ok. `violations: 4`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | NOT MET | Steps 1, 3 and 4 meet P2. Step 2 shows `1 failed, 255 passed`: the out-of-scope count pin (soft finding). |
| 2 | MET | Step 5 prints `0` |
| 3 | MET | `test_c5_each_emit_path` and `test_c4_c5_collision_c5_wins_on_bias` pass with their old assertions (they are inside the 255 passed of step 2) |
| 4 | MET | The commits on `audit-T-AUD-329` hold only Files-to-touch paths, plus the blocker JSON that the header authorises. `git status --porcelain` is empty after the commits. |

## Decisions the task did not specify
- In R5, three negative cases (300/400, 310/400, λ 1.05) would pass on the base by themselves. Each test pairs its case
  with the 299/400 positive control, so every new test fails on the base and still kills its mutant.
- The FIELD_HELP checks are in `apps/ui/tests/test_t_aud_329_field_help.py`. `import ui_payload` does not resolve from
  `apps/wired`: it raises `ModuleNotFoundError`, and `apps/wired/pyproject.toml` `pythonpath` has no `apps/ui`.
- The new ingestion field and the composition pass-through each get a `# consumer:` comment, as their neighbours have.
- I did not edit `test_t_aud_4s_raw_obd_checked.py` (invariant 2). The fix is in the blocker JSON: line 45 `31` →
  `32`, and the docstrings on lines 3 and 44.

## Pre-existing changes preserved
None existed: `git status --porcelain` was empty at the start.

## Rollback
On `audit-T-AUD-329`, run `git revert` on the task commits, or `git reset --hard 78f44f81`. Neither touches `main`.

## Remaining risks or uncertainties
- Step 2 stays red until Cowork updates the count pin from 31 to 32.
- No v7 corpus case has a desired pressure, so the branch now never fires on corpus data (this matches the task
  context). The existing fuel_rail sites in `load_corpus.py` and `test_ui.py` are unchanged (out of scope).

## Branch and log

```
$ git -C repo branch --show-current
audit-T-AUD-329
$ git -C repo log --oneline 08d3bbf7..HEAD   (before the amend that adds this block; the amend changes the top hash only)
8bcd407d docs(T-AUD-329): progress note, soft blocker record, result
6418b743 fix(T-AUD-329): C5 fuel delivery shortfall on actual < 75 % of desired rail pressure (S037 P008A)
78f44f81 T-AUD-329: task file and sidecar (C5 fuel rail relative test, tier 3)
```
