# T-AUD-29 — authoring sidecar (Windows Cowork, 2026-12-05)

Input: operator 2026-12-05 "check code of each module-lab if wiki figures are in line - also check each doc".
COMLab wiki register, the reference for T-AUD-30 (code) and T-AUD-31 (docs). Tier 2 (inventory by the T-AUD-28 recipe):
no survey, `Plan: NONE`. Route: Hydrogen lane, medium (agyloop live, PID 13716, scheduled task).

### Verified context ###
1. **P1** from `register.py extract --lab comlab --set wiki` on this branch (15 files, 2278 lines).
2. **Size.** T-AUD-28 (369 candidates, inventory + linking) took 15 min headless; 517 here, so 40 min.
3. **T-AUD-28 review gap fixed here:** R2 compares with the closing value of any status, not only `FIX_` (the INTERNAL
   triangle ruling INVALID < 12 was missed there).

### Rulings and the tradeoff that lost ###
- **Gas figures link to the GASLab wiki; COMLab-own figures stay unlinked here.** Lost: linking CK code claims in the
  same row (two deliverables; that is T-AUD-30).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | scratch claims file of one `NON_DOMAIN` row per candidate (prefix CW): `CLAIMS OK comlab/wiki candidates 517 covered claims 517`; scratch removed |
| step 2 | RAN | `0` on the spec commit |

### Exclusivity ###
No other implementer runs.

### Progress hook ###
T-AUD-29: COMLab wiki claim register, gas figures linked to the GASLab wiki.

### Cold read ###
cold read 2026-12-05: skipped, plan-gated (tier 2, no contradiction grep hit).

### Correction history ###
(none)
