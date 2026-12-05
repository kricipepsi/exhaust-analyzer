# T-AUD-35 — authoring sidecar (Windows Cowork, 2026-12-05)

Input: operator 2026-12-05 "check code of each module-lab if wiki figures are in line - also check each doc".
OBDLab wiki register, the reference for T-AUD-36 (code) and T-AUD-37 (docs). Tier 2 (inventory by the T-AUD-28 recipe):
no survey, `Plan: NONE`. Route: Hydrogen lane, medium (agyloop live, PID 13716, scheduled task).

### Verified context ###
1. **P1** from `register.py extract --lab obdlab --set wiki` on this branch (1 files, 1311 lines).
2. **Size.** T-AUD-28 (369 candidates, inventory + linking) took 15 min headless; 331 here, so 40 min (T-AUD-29: 517 in 7 min, T-AUD-32: 581 in 5 min on the lane).
3. **T-AUD-28 review gap fixed here:** R2 compares with the closing value of any status, not only `FIX_` (the INTERNAL
   triangle ruling INVALID < 12 was missed there).

### Rulings and the tradeoff that lost ###
- **Link to every existing wiki register (W,CW,TW).** Lost: GASLab only (labs share trim, timing and PID figures).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | scratch claims file of one `NON_DOMAIN` row per candidate (prefix OW): `CLAIMS OK obdlab/wiki candidates 331 covered claims 331`; scratch removed |
| step 2 | RAN | `0` on the spec commit |

### Exclusivity ###
No other implementer runs.

### Progress hook ###
T-AUD-35: OBDLab wiki claim register, linked to the other wiki registers.

### Cold read ###
cold read 2026-12-05: skipped, plan-gated (tier 2, no contradiction grep hit).

### Correction history ###
(none)
