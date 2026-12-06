# T-AUD-84 — G8 ruling (Windows Cowork inline, 2026-12-06; fix plan ruling: thresholds and internal values are ruled)

No fetched page states these gas values; the bounds are the GASLab state gates that decide which readings reach each
rule (`labs/gaslab/gaslab/data/gas_lab_ontology.yaml`): WORN_ENGINE CO2 13.0-16.0, O2 <= 0.3; WORN_VALVE_SEALS HC
75-250; WORN_PISTON_RINGS HC <= 100, O2 <= 0.5 (idle); POA_SIGNATURE HC >= 500; CAM_TIMING_RETARDED_MAP HC 400-1200,
λ 0.75-0.88. A text or rule value outside its own state gate describes a reading that never reaches it.
- P087 MW-004 description "CO2 < 12" (`labs/comlab/registry/rules/mechanical_wear.json:133`, v2, text only) vs wiki
  W0488 11-13 % and the state gate 13.0-16.0. Choice: the description says "CO2 slightly low" with no number. Fix
  side: code (text). The gate-vs-wiki band conflict itself goes to T-AUD-123. Lost: "< 12" (no reading reaches it).
- P089 MW-002 DEFINITIVE `hc >= 200` (`mechanical_wear.json:70`, v2 rule) vs wiki W0573 300-500 ppm at idle. Choice:
  keep 200: it sits inside the state gate (75-250), so the DEFINITIVE tier can fire. Fix side: none here; the
  ontology 75-250 vs wiki 300-500 conflict goes to T-AUD-123 (a sourcing row). Lost: 300 (above the gate's 250: the
  DEFINITIVE tier would never fire).
- P094 MW-001 SUGGESTIVE `o2 >= 1.5` (`mechanical_wear.json:36`, v2 rule) vs wiki W0589 O2 < 0.5 % at idle. At idle
  the state gate (O2 <= 0.5) makes the row dead; on the 2500 rpm route it scores a high-O2 (misfire or lean)
  reading as worn rings. Choice: `o2 le 0.5` (oil burning keeps O2 low; this separates rings from misfire). Fix side:
  code. Lost: keep `>= 1.5` (scores the misfire signature as rings); delete the row (loses the 2500 rpm separation).
- P097 ERR-MW-007 text "HC 150-500" (`labs/comlab/comlab/config/kg/mechanical_wear.json:189`) vs POA_SIGNATURE gate
  HC >= 500 and wiki W0600 > 500. Choice: "HC > 500 ppm". Fix side: code (text). Lost: 150-500 (no reading reaches it).
- P098 ERR-CT-003 `ui_diagnostic_string` "HC 1000-3000 ppm with mild rich lambda" (`global_fault_registry.json`) vs
  the state gate HC 400-1200, λ 0.75-0.88 and wiki W0697 400-1200. Choice: "HC 400-1200 ppm with rich lambda
  (0.75-0.88)". Fix side: code (text). Lost: 1000-3000 / "mild" (contradicts every reading that reaches it).
- Split (strict): T-AUD-85 = the P094 v2 rule change (tier 3, corpus rehearsal: v2 is the default path); T-AUD-124 =
  the three texts (P087 P097 P098, inline tier 1); T-AUD-123 = sourcing of the GASLab WORN_ENGINE CO2 and
  WORN_VALVE_SEALS HC bands against the atlas.
