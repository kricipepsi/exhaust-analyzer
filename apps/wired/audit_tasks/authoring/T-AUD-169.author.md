# T-AUD-169 — authoring sidecar (Windows Cowork, 2026-12-07)

Input: ledger row T-AUD-169 (split from T-AUD-149). Surveyed on `fix/T-AUD-171` (cfd2ae8b). Tier 2: Hydrogen medium on
the lane (operator 2026-12-07); second-model review by `ops/second_review.py`.

### Verified context ###
1. The one production caller is `apps/wired/wired/composition.py:245` `.process(request)` (rg `\.process\(` outside tests).
2. `fault_code=` callers: `tests/e2e/test_pipeline_round_trip.py` (3 override tests), `tests/unit/test_t_coma_8_vin_confidence_paths.py` (1 parametrized case).
   `build_differential_siblings`: the override path and `test_build_differential_siblings_from_kg_node`;
   `_resolve_output_fault_family`: only `build_differential_siblings`; `_OVERRIDE_PATH_*` and `_stage_c_enrich`: only the override path (rg).
3. **P1** `hook_check.py` on the tip: `LEFT 21` (pasted from the run).
4. Rehearsal (`recheck/T-AUD-169/rehearse.py`, then the e2e comment/banner edit, then `ruff --select F401 --fix`):
   `LEFT 0`; ruff 2 F401 (router `KGNode`; T-COMA-8 `pytest`) then clean; comlab 449 (454 - 4 tests - 1 case),
   wired 193, ui 79; corpus changed 0 of 314, 223 of 314, gained 0 lost 0. Patch `recheck/T-AUD-169/rehearsal.patch`.
5. **P2 before** = the T-AUD-171 accepted state: comlab 454, wired 193, ui 79.

### Rulings and the tradeoff that lost ###
- Delete the override tests rather than move them to real routing: they test KG enrichment that v2 never shows
  (`route()` builds its own `fault_enrichment`). Lost: re-target them to a routed case (new tests, not retirement).
- T-COMA-8 keeps its routed case only. Lost: keep the parametrize with one value (noise).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN / SIMULATED | `LEFT 21` before (fact 3); `LEFT 0` after the rehearsal (fact 4) |
| step 2 | RAN / SIMULATED | before 454/193/79; after 449/193/79 (fact 4) |
| step 3 | SIMULATED | 2 F401 removed by R4, then `All checks passed!` |
| step 4 | SIMULATED | `changed 0 of 314`, `family accuracy 223 of 314 (before 223)`, `gained 0 lost 0` |

### Exclusivity ###
Runs alone on `fix/T-AUD-169`, cut from the accepted T-AUD-171 tip (cfd2ae8b).

### Progress hook ###
T-AUD-169: process() has one path; fault_code hook, _stage_c_enrich, KG siblings gone; LEFT 0, comlab 449.

### Cold read ###
cold read 2026-12-07: skipped, plan-gated (Plan NONE, no contradiction grep hit).

### Correction history ###
