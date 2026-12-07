# T-AUD-232 — authoring sidecar (Windows Cowork, 2026-12-07, pre-authored for the overnight loop)

Input: split from T-AUD-166. Surveyed on `fix/T-AUD-221` (1eb007b6). Tier 2.

### Verified context ###
1. Code `labs/obdlab/obdlab/core/o2_normalizer.py:32-39`: `_ZONE_RICH_BOUNDARY = 0.60`, `_ZONE_MIN_VOLTAGE = 0.10`,
   `_ZONE_MAX_VOLTAGE = 0.90`; `volts < _ZONE_MIN_VOLTAGE` → `O2_CHANNEL_FAULT`, `STUCK_LEAN` (:125-131); `>
   _ZONE_MAX_VOLTAGE` → `STUCK_RICH` (:132-138). Wiki §11.1 (`OBDLab_KG_Wiki.md:485-489`) 5 zones, λ 1.00 for
   0.41–0.59; §6.7 (`:278-281`) STUCK_LEAN pinned < 0.2 V, STUCK_RICH pinned > 0.85 V.
2. RK0014 (code register) `0.60`, `RESOLVED T-AUD-104`.
3. HLD:164-167, LLD:196,200,201,216-219, BDD:183,188 read with sed (texts in the task's R1).
4. **P1** `SLICE FAIL open 10 of 10`; **P3** `GATES OK 19`; P4 before `2`, `5` (MEASURED).
5. Finding (registered as T-AUD-240): the code's STUCK_LEAN/STUCK_RICH fire only outside 0.10–0.90 V; the wiki
   defines them as pinned below 0.2 V / above 0.85 V. A sensor pinned at 0.15 V is a wiki STUCK_LEAN and a code LEAN.

### Rulings and the tradeoff that lost ###
- OD0188 NOT_SAME: the doc's λ 1.00 zone is the collapsed 0.41–0.59 band; OW0136 is a sub-zone. Lost: re-point
  same_as to a 0.41–0.59 wiki claim (none is registered).
- Clamp claims TRIAGED to T-AUD-240, no doc edit. Lost: edit docs to 0.2/0.85 (would describe behaviour the code
  does not have).

### Gate rehearsal ###
Rehearsed on the local clone `C:/4DApp/recheck/sim-repo` with `C:/4DApp/recheck/preauthor-20261207/sim_232.py`. A first
draft without the OD0323/OD0339/OD0341 re-values gave `CLAIMS FAIL 3` (value not in line); R2 holds them.
| step | state | evidence |
|---|---|---|
| step 1 | RAN / SIMULATED | P1 before; after `SLICE OK 10` |
| step 2 | RAN / SIMULATED | resync `moved 0 changed 7 gone 0 claims re-keyed 13`; `GATES OK 19` |
| step 3 | RAN / SIMULATED | `2`, `5` before; `0`, `0` after |

### Exclusivity ###
Runs alone on `fix/T-AUD-232`, after T-AUD-231 (same claims CSV).

### Progress hook ###
T-AUD-232: OBDLab HLD/LLD O2 zones → 0.41–0.59 / 0.60–0.90; clamp claims triaged to T-AUD-240; SLICE OK 10.

### Cold read ###
cold read 2026-12-07: skipped, plan-gated (Plan NONE, no contradiction grep hit).

### Correction history ###
