# T-AUD-171 — authoring sidecar (Windows Cowork, 2026-12-07)

Input: ledger row T-AUD-171 (split from T-AUD-149). Surveyed on `fix/T-AUD-149` (89ed2230). Tier 2: Hydrogen medium on
the lane (operator 2026-12-07); second-model review by `ops/second_review.py`.

### Verified context ###
1. Since T-AUD-149 no production code reads the file: `rg global_fault_registry --type py labs apps` hits only tests,
   comments, `apps/wired/fl_tasks/capture_upstream_evidence.py` (T-FL-2 one-off), `v3/` and `audit/scratch/`.
2. **P1** `file_check.py` on the tip: `LEFT 14` (the file + 13 reads; pasted from the run).
3. Per-source counts behind R3 (Cowork run of each test's own helper on the tip): T-AUD-87 `_texts` registry 2, KG 2;
   T-AUD-61 `0.85 V` registry 2, kg/sensor_fault.json 1, registry/rules/sensor_fault.json 1; T-AUD-24c misfire lists
   registry 8, misfire.json 6, mechanical_wear.json 1; T-COMA-31 FILES 15 = registry + 14 KG files.
4. Rehearsal (`recheck/T-AUD-171/rehearse.py`; the T-COMA-31 docstring edit not simulated): `LEFT 0`; comlab 454
   (460 - 4 deleted tests - 2 parametrized T-COMA-31 cases), wired 193, ui 79; ruff clean; corpus changed 0 of 314,
   223 of 314, gained 0 lost 0. Patch `recheck/T-AUD-171/rehearsal.patch` (11 files, +10 -3008).
5. **P2 before** = the T-AUD-149 accepted state: comlab 460, wired 193, ui 79.

### Rulings and the tradeoff that lost ###
- Mixed tests keep their KG and v2-rule halves; counts are re-pinned to the remaining sources (fact 3). Lost: delete
  the mixed tests whole (their KG halves still guard live files until T-AUD-170).
- `capture_upstream_evidence.py` stays as a T-FL-2 record. Lost: delete it (changes a finished pack's tool).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN / SIMULATED | `LEFT 14` before (fact 2); `LEFT 0` after the rehearsal (fact 4) |
| step 2 | RAN / SIMULATED | before 460/193/79; after 454/193/79 (fact 4) |
| step 3 | SIMULATED | `All checks passed!` |
| step 4 | SIMULATED | `changed 0 of 314`, `family accuracy 223 of 314 (before 223)`, `gained 0 lost 0` |

### Exclusivity ###
Runs alone on `fix/T-AUD-171`, cut from the accepted T-AUD-149 tip (89ed2230).

### Progress hook ###
T-AUD-171: v1 registry file deleted; 4 tests gone, 8 mixed tests keep their KG/v2 halves; LEFT 0, comlab 454.

### Cold read ###
cold read 2026-12-07: skipped, plan-gated (Plan NONE, no contradiction grep hit).

### Correction history ###
