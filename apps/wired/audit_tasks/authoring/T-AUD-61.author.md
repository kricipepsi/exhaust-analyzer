# T-AUD-61 — authoring sidecar (Windows Cowork, 2026-12-06)

Input: fix plan G1a after T-AUD-60 (6 UNSOURCED). Tier 3 (guard logic: diagnostic gates). Survey and rehearsal by
Cowork; `Plan: NONE` (every value set by ruling R1; the rehearsal is the plan). Second-model review after the build.

### Verified context ###
1. Gate rows: `registry/rules/sensor_fault.json` SF-001 ge 0.55 DEFINITIVE, SF-002 le 0.35 DEFINITIVE, SF-003 ge 0.8
   GATING; texts > 0.7 V (global_fault_registry.json x2, kg/sensor_fault.json x1), > 0.80 V (SF-003 description).
2. `o2_voltage` resolves to the freeze-frame reading (`fault_atlas_router.py:514`): one snapshot.
3. Rehearsal on `fix/T-AUD-60` (`recheck/T-AUD-61/`): corpus 0 of 314 changed (224 equal); registry 510/5, comlab 614,
   wired 189 → 193 with the two pin re-statements of `test_t_coma_15` (direction pins: operator only); new test 4
   failed on the base, 4 passed after; ruff clean.

### Rulings and the tradeoff that lost ###
- **R1 values** (wiki zones inside the sourced bounds). Lost: code values (inside the healthy band).
- **Strict split:** P106 (OBDLab `o2_normalizer.py` zone boundary) is its own row T-AUD-104 (other lab, other
  tests). Lost: one G1a fix row.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | registry 510 passed 5 skipped; comlab 614 passed |
| step 2 | RAN | wired 193 passed; new test 4 passed (4 failed on the base) |
| step 3 | RAN | changed 0 of 314; accuracy 224 (before 224) |
| step 4 | RAN | patch saved from the rehearsal diff |

### Exclusivity ###
No other implementer runs.

### Progress hook ###
T-AUD-61: COMLab O2 voltage gates to the wiki zones (0.6 / 0.4 / 0.85 V).

### Cold read ###
cold read 2026-12-06: skipped, plan-gated (Plan: NONE; rehearsed patch; no contradiction grep hit).

### Correction history ###
(none)
