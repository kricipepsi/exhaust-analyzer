# T-AUD-76 — G5b ruling (Windows Cowork inline, 2026-12-06; fix plan ruling: trip thresholds are ruled)

The three values are `obd_live_pids` hard prune gates (`fault_atlas_router.py:1034-1042`) in the rich-fault ladder of
`labs/comlab/comlab/config/global_fault_registry.json`: ERR-RM-006 -10, ERR-RM-004 -12, ERR-RM-003 -15, ERR-RM-007 -20.
Bounds already fetched: gearmedic (`recheck/.firecrawl/aud64/q1.json:38,44`, https://www.gearmedic.net/blog/o2-sensor-voltage-read-live-data):
"Values below -10% mean it is pulling fuel because the mixture is too rich"; stuck-rich pattern "LTFT drops below
-10%. Check for a leaking injector or high fuel pressure". Rail: OEM-specific ±25-35 % (T-AUD-74; Toyota -35 %).
Rule: a prune gate drops a fault for good, so it sits at the sourced detection bound; magnitude ranking among rich
faults belongs to the scorer, not the prune.
- P024 ERR-RM-004 (EVAP purge stuck open, `:1205`): -12 -> **-10** (wiki OW0167 < -10 at stabilised idle). Fix side:
  code. Lost: keep -12 (prunes a real purge fault at LTFT -11 %).
- P025 ERR-RM-003 (leaking injector, `:1175`): -15 -> **-10**. Fix side: code. Lost: keep -15 (prunes a small drip
  leak at -10 to -15 %, the range the gearmedic page names for a leaking injector).
- P088 ERR-RM-007 (FPR diaphragm rupture, `:1270`): -20 -> **-23** (GASLab wiki W0568, `06a_fault_atlas_oil_mechanical.md:50`:
  trims pegged at the floor; DTCLab FPR cases at -25 %, TW0492/TW0493). Fix side: code. This gate is the
  discriminator, so it moves the other way (stricter). Lost: -25 (a ±25 % rail vehicle reads -24.x when pegged and
  the DTCLab cases sit on the boundary); keep -20 (admits a leaking injector at -21 % into the FPR verdict).
- The fix T-AUD-77 changes three verdict gates: tier 3 with a corpus rehearsal (before/after verdicts), not inline.
