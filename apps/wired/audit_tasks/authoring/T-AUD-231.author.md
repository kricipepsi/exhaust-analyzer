# T-AUD-231 — authoring sidecar (Windows Cowork, 2026-12-07, pre-authored for the overnight loop)

Input: split from T-AUD-166 (roots CW0082, OW0023, CW0139). Surveyed on `fix/T-AUD-221` (1eb007b6). Tier 2.

### Verified context ###
1. **P4**: `ObdLabDnaView.model_fields` → 9: engine_displacement_liters, rated_rpm, idle_rpm_low, idle_rpm_high,
   stress_idle_rpm_target, air_metering_strategy, upstream_o2_type, induction_type, confidence (MEASURED).
2. Docs say 7 (PRD:23, PRD:145 table of 7 rows, DLD:132 table of 7 rows); COMLab wiki `03_vehicle_dna_pruning.md:60`
   says 10 and lines 67-68 list 10 names incl. cylinder count, EGR, resolved horizon (removed per ADR, ARCH-2).
3. CW0082 register `0–100`, wiki line 96 `0–200`; OW0023 register `−40–80`, wiki line 114 `−40 | 140`
   (both wiki lines edited by T-AUD-89; registers not re-valued).
4. **P1** `SLICE FAIL open 12 of 12`; **P3** `GATES OK 19` (MEASURED).

### Rulings and the tradeoff that lost ###
- Code is the truth for a field count. Lost: a research prompt (no outside source states this app's schema).
- New table rows appended (rows 8, 9), not inserted in code order. Lost: code order (renumbers 5 table lines, more
  CHANGED candidates for no reader gain).

### Gate rehearsal ###
Rehearsed on the local clone `C:/4DApp/recheck/sim-repo` with `C:/4DApp/recheck/preauthor-20261207/sim_231.py`.
| step | state | evidence |
|---|---|---|
| step 1 | RAN / SIMULATED | P1 before; after `SLICE OK 12` |
| step 2 | RAN / SIMULATED | resync obdlab-docs `moved 139 changed 3 gone 0 claims re-keyed 136`, comlab-wiki `moved 0 changed 1`; `GATES OK 19` |
| step 3 | RAN | `9` |
| step 4 | RAN / SIMULATED | `0 0 0` before; `1 1 1` after |

### Exclusivity ###
Runs alone on `fix/T-AUD-231`, after T-AUD-166 (same claims CSV).

### Progress hook ###
T-AUD-231: ObdLabDnaView 9 fields in docs+wiki; CW0082/OW0023 re-valued; 12 OBDLab envelope claims agree; SLICE OK 12.

### Cold read ###
cold read 2026-12-07: skipped, plan-gated (Plan NONE, no contradiction grep hit).

### Correction history ###
