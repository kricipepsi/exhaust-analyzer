# T-AUD-408 — authoring sidecar (Windows Cowork, 2026-12-10)

Input: survey 356 Q5-Q6 and `reviews/REVIEW_T-AUD-356.md` rulings; T-AUD-407 (accepted) put
`cylinder_count_decoded` (None when unknown) into the sanitized payload metadata. Tier 3, Opus 5.5 medium headless.

### Verified context ###
1. MW-007 legs at `audit-T-AUD-407` f9385c14: `o2 lt 4.0 GATING` (`mechanical_wear.json` lines 295-298) and
   `none_present DEFINITIVE` (lines 322-324); `schema_v2.py` line 170 `units: str | None` (free text).
2. Base v7 run `20261210_161518`: MW-007 appears (verdict or sibling) on CSV-120 only.
3. Register drift from 407 repaired on 407 (`b146f79e`); four `CLAIMS OK`, `OK facts` at f9385c14.

### Rulings and the tradeoff that lost ###
- Rehearsal changed the design once (scripts `C:/4DApp/recheck/T-AUD-408/apply_sim.py`, `compare.py`):
  1. scaled O2 edge only (`sim.diff`): verdicts and counts unchanged, but era1_012 (3 cyl, P0301) and era2_004
     (4 cyl, P0301) gained an MW-007 sibling at 0.95: a failed `none_present` DEFINITIVE leg only lowers the score.
     Lost: a mechanical-wear differential on DTC-confirmed misfires is wrong.
  2. plus the DTC leg at GATING (`sim_v2.diff`): chosen. Only CSV-120's MW-007 sibling moves 1.0 -> 0.95.
- GATING `none_present` is an existing pattern (another MW rule at line 250, cam_timing, sensor_fault, no_fault).
- Plan NONE: the rehearsal settled every choice. Lost: a plan round trip.
- MW-007 `passes_cases` CSV-120 is oracle MF-001: pre-existing label tension, left (not this claim).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1, step 2 | SIMULATED | design 2 applied by script, restored by `git checkout`: comlab registry `2 failed, 633 passed, 5 skipped` (only the two P4 tests), comlab tests `403 passed`; wired `209 passed`; ui `138 passed` |
| step 3, step 4 | SIMULATED | run `20261210_161704` vs base `20261210_161518`: `compared 314`, counts unchanged (P3); only CSV-120's MW-007 sibling 1.0 -> 0.95 (P2) |
| step 5, step 6 | SIMULATED | with the edit uncommitted: `CLAIMS FAIL` comlab (drift K3087/K3088 and the shim's moved lines), as expected before R7's resync; `OK facts` |
| step 7 | DEFERRED | empty |

### Exclusivity ###
Touches the shim, `mechanical_wear.json` and the comlab register: no other row may run beside it.

### Progress hook ###
T-AUD-408: MW-007 O2 edge by cylinder count (S040) + DTC leg GATING; CK0484 CONFIRMED.

### Cold read ###
cold read 2026-12-10: skipped, plan-gated (Plan: NONE; rehearsed; no contradiction grep hit).
