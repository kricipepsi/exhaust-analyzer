# T-AUD-77 — authoring sidecar (Windows Cowork, 2026-12-06)

Input: fix plan G5b after ruling T-AUD-76. Tier 3 (guard logic: verdict prune gates). Survey and rehearsal by
Cowork; `Plan: NONE` (every value set by ruling R1; the rehearsal is the plan). Second-model review after the build.

### Verified context ###
1. Gate rows (`global_fault_registry.json`, `obd_live_pids.longft1`, `LESS_THAN_OR_EQUAL`): ERR-RM-003 -15.0,
   ERR-RM-004 -12.0, ERR-RM-007 -20.0 (registry walk by `fault_id`, 2026-12-06). Ladder neighbours: ERR-RM-006 -10.0,
   ERR-CF-005 -10.0, ERR-MF-002 -5.0, ERR-CF-006 `>= -10.0`.
2. The prune is `fault_atlas_router.py` phase 3 ("Phase 3 — OBD operator checks"), `evaluate_operator` per pid.
3. Rehearsal on `fix/T-AUD-74` (`recheck/T-AUD-77/`): corpus 0 of 314 changed (223 equal); v7 corpus cases with
   `obd_longft1` in (-12,-10]: 8, in (-15,-10]: 14, in (-23,-20]: 3, none change a verdict. registry 557/5,
   comlab 614 → 621 with the new file, wired 193; new test 3 failed 4 passed on the base, 7 passed after; ruff check
   and format clean.

### Rulings and the tradeoff that lost ###
- **R1 values** (T-AUD-76). Lost: the code values (prune real rich faults at -10 to -15 %; admit an injector at -21 %
  into FPR).
- **One row:** the three gates share one file, one test and one pass line. Lost: one row per gate (three dispatches
  for three one-line edits).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | registry 557 passed 5 skipped; comlab 621 passed |
| step 2 | RAN | wired 193 passed; new test 7 passed (3 failed, 4 passed on the base) |
| step 3 | RAN | changed 0 of 314; accuracy 223 (before 223); gained 0 lost 0 |
| step 4 | RAN | patch saved from the rehearsal diff |

### Exclusivity ###
No other implementer runs.

### Progress hook ###
T-AUD-77: rich LTFT prune gates RM-003/RM-004 -> -10, RM-007 -> -23 (ruling T-AUD-76).

### Cold read ###
cold read 2026-12-06: skipped, plan-gated (Plan: NONE; rehearsed patch; no contradiction grep hit).

### Correction history ###
(none)
