# T-AUD-168 — authoring sidecar (Windows Cowork, 2026-12-07, pre-authored for the overnight loop)

Input: ledger row T-AUD-168 (T-AUD-163 second review F3). Surveyed on `fix/T-AUD-221` (1eb007b6). Tier 1 (the
case table is complete): Hydrogen medium on the lane.

### Verified context ###
1. `_check_obd_evidence` (integration_shim.py:603): missing reading → False; `lt le gt ge eq` need `ev.value is not
   None`; `in_range` needs both bounds, inclusive. `OBDEvidence._check_operator_values` (schema_v2.py) raises for a
   scalar operator without `value` and for `in_range` without bounds or with `range_low >= range_high`.
2. **P1**: `grep -l '_check_obd_evidence' labs/comlab/registry/tests/*.py | wc -l` → `0`.
3. **P4 before**: `pytest -q registry/tests --deselect registry/tests/test_render_case_library.py` → `554 passed, 5
   skipped, 4 deselected` (MEASURED; the deselect keeps `case_library.html` untouched).
4. Rehearsal: the R1 cases as `C:/4DApp/recheck/T-AUD-168/draft_test.py`, copied into the tree, then removed:
   `28 passed`; `mutants.py` → `killed 10 of 10`; ruff `All checks passed!`; `git status --porcelain` empty after.
   So P4 after = 554 + 28 = 582.

### Rulings and the tradeoff that lost ###
- Tier 1, not 2: the case table and the mutant runner leave no design choice. Lost: tier 2 with a free test design.
- `model_construct` for the defensive branches. Lost: leave them untested (the `pragma`-free `return False` lines
  would stay dark).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN / SIMULATED | `0` before (fact 2); `1` with the draft in place |
| step 2 | SIMULATED | `28 passed` (fact 4) |
| step 3 | SIMULATED | `killed 10 of 10`, status clean (fact 4) |
| step 4 | RAN / SIMULATED | before fact 3; after 582 by the draft's 28 cases |
| step 5 | SIMULATED | `All checks passed!` (fact 4) |

### Exclusivity ###
Runs alone on `fix/T-AUD-168`. Step 3 rewrites `integration_shim.py` for about 30 s: no other row may run tests on
the same checkout meanwhile (the lane worktree is private).

### Progress hook ###
T-AUD-168: 28 NEW boundary tests for _check_obd_evidence; mutants killed 10 of 10; registry 582 passed.

### Cold read ###
cold read 2026-12-07: skipped, plan-gated (Plan NONE, no contradiction grep hit).

### Correction history ###
