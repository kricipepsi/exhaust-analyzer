# T-AUD-810 — authoring sidecar (Windows Cowork, 2026-12-14, pre-authored for the overnight run)

Input: ledger row T-AUD-810 (triage S1, T-AUD-673 D8). Tier 2: agy lane, Neon medium. Plan REQUIRED.
Code row: second review by Codex gpt-6.2-sol medium.

### Verified context ###
1. Probe T-AUD-673/D8 on cc2c8a13: `REPRO D8 idle=CATALYST_OVERWHELMED(1.000) dual=EVAP_CANISTER_SATURATED(0.951)`.
2. `resolution.py` Rule 7.6: `survivors = [c for c in survivors if c not in ("CATALYST_NOT_LIGHTING_OFF", "CATALYST_OVERWHELMED")]` under the λ precondition.
3. Probe D8 reading idle `GasReading(hc=400, co=3.0, co2=11.0, o2=0.5, nox=700)`.
4. Baselines on cc2c8a13: gaslab `345 passed, 1 skipped, 4 deselected`; wired `282 passed`.

### Rulings and the tradeoff that lost ###
- Plan REQUIRED on a tier-2 row: the OVERWHELMED test under rich fuelling is a domain choice. Lost: Cowork picks a band now without the wiki quote.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | base on cc2c8a13: REPRO |
| step 2 | RAN | base on cc2c8a13: `345 passed, 1 skipped, 4 deselected` |
| step 3 | RAN | base on cc2c8a13: `282 passed` |
| step 4 | DEFERRED | clean for this row's files |

### Exclusivity ###
resolution.py. Order: 810, then 809, then 808 (same block or file).

### Progress hook ###
T-AUD-810: λ precondition drops only NOT_LIGHTING_OFF; D8 NOREPRO.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)
