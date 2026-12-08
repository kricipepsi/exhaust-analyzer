# T-AUD-165 — authoring sidecar (Windows Cowork, 2026-12-07, pre-authored for the overnight loop)

Input: ledger row T-AUD-165. Surveyed on `fix/T-AUD-221` (1eb007b6). Tier 1: Hydrogen medium on the lane, or Cowork
inline when a dispatch costs more than the edit.

### Verified context ###
1. `grep -c 'ERR-' labs/comlab/tests/e2e/test_real_routing.py` → `2` (docstring line 3 and the assert at line 70).
2. **P3** (Cowork probe, `_make_request(obd_payload=sensor_biased_high() with control_module_voltage_v 11.0)`):
   gate False → `SF-002 O2_SENSOR_BIASED_LOW`; gate True → `SF-002 None`; gate True at 12 V → `SF-002
   O2_SENSOR_BIASED_LOW`. So `fault_code != "SF-001"` would also be vacuous: the ledger's suggested fix is wrong.
3. The file holds 2 tests (`2 passed`); COMLab `tests` → `373 passed` (MEASURED on the survey tip).
4. Other `"ERR-..."` asserts in the tree (rg): `ERR-CONTRACT-*`, `ERR-ABORT-*`, `ERR-CF-001`, `ERR-IGN-001` — live
   codes of the error and abstain paths, not v1 fault codes.

### Rulings and the tradeoff that lost ###
- Delete the vacuous assert. Lost: re-state it as `!= "SF-001"` (the ledger text): fact 2 shows it cannot fail.
  Lost: assert `== "SF-002"`: it would pin that the gate does not reach routing, which T-AUD-239 has not ruled.
- The docstring describes tests the file no longer holds; replaced by one line.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN / DEFERRED | `2` before (fact 1); after R1 the observable is `0` (both `ERR-` lines are the R1 lines) |
| step 2 | RAN / DEFERRED | `2 passed`, `373 passed` before (fact 3); R1 deletes no test, so the counts stay |
| step 3 | DEFERRED | ruff on the edited file: `All checks passed!` |

### Exclusivity ###
Runs alone on `fix/T-AUD-165`, cut from the previous accepted tip.

### Progress hook ###
T-AUD-165: vacuous ERR-SF-001 assert gone (fault_code is SF-002 with gate on and off); 2 passed, comlab 373.

### Cold read ###
cold read 2026-12-07: skipped, plan-gated (Plan NONE, no contradiction grep hit).

### Correction history ###
