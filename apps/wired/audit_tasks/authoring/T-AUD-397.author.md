# T-AUD-397 — authoring sidecar (Windows Cowork, 2026-12-10)

Input: survey T-AUD-396 Q2 step 1 (reviewed in `reviews/REVIEW_T-AUD-396.md`, finding 1). Tier 2, Opus 5.5 medium
headless (agy out, operator 2026-12-09). Pattern: T-AUD-350 (code, NEW test, corpus delta, register resync).

### Verified context ###
1. P1/P2/P3: comlab `1023 passed, 5 skipped` (T-AUD-393 review run; T-AUD-395 and T-AUD-401 touched only apps/wired
   and the register); apps/wired `205 passed` (T-AUD-395 run); apps/ui `138 passed`.
2. P4: `integration_shim.py:438` `elif source == "perception":` (grep -n, 2026-12-10, branch audit-T-AUD-396).
3. `perception_contradiction.py:186-191`: guard returns `bias_verdict=None, guard_suppressed=True` and keeps the delta.
4. Only one dispatch pid uses the `perception` source: `lambda_perception_delta` (`integration_shim.py:312`). 21 rule
   rows read it (sensor_fault.json, ecu_fault.json; grep of `"pid": "lambda_perception_delta"`).
5. No test under labs/comlab or apps sets `guard_suppressed` (Grep, 0 files).
6. Register checks on 7897434c: four `CLAIMS OK` (T-AUD-401); `OK facts`.

### Rulings and the tradeoff that lost ###
- Guard in the resolver (one place, every reader). Lost: per-rule guard rows (21 rows, and the next rule would forget).
- Guard on `guard_suppressed`, not on `bias_verdict is None`. Lost: requiring a bias verdict (it would also drop the
  6 SF-002 verdicts where the guard was False and no verdict formed; that is SF-002's `perception_flag` question,
  T-AUD-398).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1, step 2 | SIMULATED | R1 applied by a script (`pr.get`/`getattr` guard after `pr is None`), suites run, file restored by `git checkout`: comlab `1023 passed, 5 skipped`; apps/wired `2 failed, 203 passed`, the two failures are `test_oil_cases.py::test_known_blocked_oil_cases_document_current_non_route` and `::test_pcv_captures_gaslab_chemical_state` (`assert 'CF-001' == 'SF-002'`), now named in Files to touch |
| step 3, step 4 | SIMULATED | same simulated edit: fault_family 91 -> 93, other counts unchanged; step 4 vs base run 20261210_140905: CSV-100 SF-002->MF-001, EXP-N002 EF-001->MF-002, EXP-N005 SF-001->CF-001, EXP-N014/EXP-N018/MECH-001/case_044 SF-002->CF-001, EXT-216 SF-002->MF-001, case_001 EF-001->MF-002, all FAIL->FAIL, `compared 314` (`recheck/scratch/t397_sim_moves.txt` holds the earlier wide form) |
| step 5, step 6 | RAN (base) | four `CLAIMS OK`; `OK facts` (T-AUD-401) |
| step 7 | DEFERRED | empty |

### Rulings and the tradeoff that lost (simulation) ###
- fault_family failures rise 91 -> 93 under the simulation: accepted. A suppressed comparison is no evidence; the new
  winners (CF-001, MF-001) expose the router-lift order of T-AUD-398, which is where those cases are fixed. Lost:
  keeping a scored false delta because it happened to name a closer family.

### Exclusivity ###
Touches `integration_shim.py` and the comlab register: no parallel row on these files. T-AUD-398 waits on it.

### Progress hook ###
T-AUD-397: guard-suppressed perception delta resolves to None; corpus delta (P5 SF-002 cases) and register resync.

### Cold read ###
cold read 2026-12-10: skipped, plan-gated (Plan: NONE; no contradiction grep hit).
