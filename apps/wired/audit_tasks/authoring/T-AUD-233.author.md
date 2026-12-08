# T-AUD-233 — authoring sidecar (Windows Cowork, 2026-12-07, pre-authored for the overnight loop)

Input: split from T-AUD-166 (WOT root TW0172, VE root OW0071, and "LLD:173 vs :179 VE cutoff"). Surveyed on
`fix/T-AUD-221` (1eb007b6). Tier 1.

### Verified context ###
1. LLD_OBDLab.md:173 `_CUTOFF_VE_SKEW           = 90.0  # VE% — sensor skew ceiling`; :179 `FAULT_VE_SENSOR_SKEW:
   bucket==STABILIZED_IDLE AND ve>85 AND induction==NATURALLY_ASPIRATED`; code `ve_engine.py:50` 85.0.
2. TW0172 = DTCLab `wiki/03_fuel_trim_grammar.md:111` "TFT validity non-WOT throttle gate < 80 %"; OBDLab code
   `analytics_preconditions.py:38` `WOT_THROTTLE_THRESHOLD = 90`; HLD:197 `Gate 6: throttle_pos ≥ 90 → WOT_ACTIVE`.
3. **P1** `SLICE FAIL open 5 of 5`; **P3** `GATES OK 19` (MEASURED).

### Rulings and the tradeoff that lost ###
- WOT NOT_SAME: two labs, two data sources (live PIDs vs freeze frame). Lost: a cross-lab alignment row now (no
  written list asks for it; noted here for the reviewer).

### Gate rehearsal ###
Rehearsed on the local clone `C:/4DApp/recheck/sim-repo` with `C:/4DApp/recheck/preauthor-20261207/sim_233.py`.
| step | state | evidence |
|---|---|---|
| step 1 | RAN / SIMULATED | P1 before; after `SLICE OK 5` |
| step 2 | RAN / SIMULATED | resync `moved 0 changed 1 gone 0 claims re-keyed 1`; `GATES OK 19` |
| step 3 | RAN / SIMULATED | `1` (90.0) before; `0` then `1` after |

### Exclusivity ###
Runs alone on `fix/T-AUD-233`, after T-AUD-232 (same files).

### Progress hook ###
T-AUD-233: LLD VE skew 90.0→85.0; WOT gate claims ruled (OBDLab 90 vs DTCLab 80 not same); SLICE OK 5.

### Cold read ###
cold read 2026-12-07: skipped, plan-gated (Plan NONE, no contradiction grep hit).

### Correction history ###
