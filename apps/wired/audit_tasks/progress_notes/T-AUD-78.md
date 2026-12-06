# T-AUD-78 — G5c ruling (Windows Cowork inline, 2026-12-06; fix plan ruling: trip thresholds are ruled)

All four values are v1 `obd_live_pids` gates in `labs/comlab/comlab/config/global_fault_registry.json` (read on the
v1 path, `USE_V2_REGISTRY=0`) or the GASLab wiki rows they mirror. Bounds already settled: healthy trim band ±10 %
and rich bound -10 % (gearmedic, T-AUD-76); OEM rail ±25-35 % (Toyota P0171/P0172 ±35 %, T-AUD-74).
- P095 ERR-MW-003 upper edge `shrtft1` +10 (`:672`) vs wiki W0591 "~ 0" at idle (`labs/gaslab/wiki/06a_fault_atlas_oil_mechanical.md:75`).
  Choice: keep +10; the wiki row states the band: trims "within ±10 % (healthy band)". Fix side: wiki. Lost: a ±3 %
  noise floor as the gate (prunes worn rings on normal STFT switching).
- P096 ERR-MW-003 lower edge -10 (`:671`) vs wiki W0597 "<= -12 %" at 2500 rpm (`:76`). The gate has no rpm
  condition, so it must admit the 2500 rpm signature. Choice: IN_RANGE `[-25.0, 10.0]` (the common ±25 % rail).
  Fix side: code. Lost: keep -10 (rejects the wiki's own ring signature); remove the constraint as v2 MW-001 did
  (a larger change on a path being ruled gate by gate).
- P099 ERR-CT-003 `shrtft1 > 5.0` (`:881`) vs wiki W0710 total trim -10 to -35 % (`06b_fault_atlas_valvetrain_egr_combustion.md:43`,
  state CAM_TIMING_RETARDED_MAP, λ 0.75-0.88 rich). The gate points the wrong way: a rich state with a positive-trim
  gate never fires. Choice: `longft1 LESS_THAN_OR_EQUAL -10.0` (the learned part of total trim carries a steady
  fault; -10 is the rich bound). Fix side: code. Lost: `shrtft1 <= -10` (STFT returns near 0 once LTFT has learned
  the fault, so the gate would prune a warm, adapted engine); -27 (the page's idle figure, unsourced, prunes mild cases).
- P102 ERR-CF-006 `longft1 >= -10.0` (`:261`) vs wiki W0906 "≈ 0" (`labs/gaslab/wiki/07_catalyst_postcat_logic.md:94`).
  Choice: IN_RANGE `[-10.0, 10.0]` (adds the missing upper bound, carried finding "ERR-CF-006 has no upper LTFT
  bound"); the wiki row states "within ±10 % (healthy band)". Fix side: both. Lost: keep `>= -10` (a +15 % lean trim,
  a vacuum-leak sign, passes the oil-poisoning gate).
- The fix T-AUD-79 changes three verdict gates (MW-003, CT-003, CF-006) and two wiki rows: tier 3 with a corpus
  rehearsal; split if the wiki edits do not share its pass line.
