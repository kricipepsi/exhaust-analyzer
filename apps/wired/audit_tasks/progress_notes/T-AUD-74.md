# T-AUD-74 — G5a ruling (Windows Cowork inline, 2026-12-06; fix plan ruling: trip thresholds are ruled)

Bounds from pages already fetched (`recheck/.firecrawl/deepA/toyota_2gr.md:52,91-92`, `toyota_di.md:37`, Toyota
repair manual P0171/P0172; analysis `external_research/ROUND2_DEEP_A_ANALYSIS.md:37`) and the COMLab wiki
(`labs/comlab/wiki/02_lab_input_contract.md:112-114`: ±15-25 % typical rule threshold, > ±25 % saturated).
- P054 trim authority limit (`kg/ecu_fault.json:14`, code "typically ±25%"): Toyota sets lean/rich at an average
  total trim of +35 % / -35 %, so a ±25 % rail is not universal. Choice: the text says the limit is OEM-specific,
  about ±25 to ±35 %. Fix side: code. Lost: ±35 % alone (Honda +33 and Ford/BMW 25 of the closing basis are not
  fetched; one number would mislead on the other makes) and ±25 % alone (calls Toyota trims of 25-35 % saturated).
- P003/P004 saturation band (`kg/ecu_fault.json:16`, code "+20 to +25 %" / "-20 to -25 %"): 20-25 % lies inside
  the wiki's typical rule band, not past it. Choice: positive saturation "pegged beyond +25 %, at the OEM rail",
  negative "beyond -25 %". Fix side: code. Lost: keep 20-25 % (over-calls ERR-EF-001 for a 22 % vacuum leak trim).
- Constraint for T-AUD-75: `mechanical_failure_mode` is capped at 280 chars (`comlab/schemas/kg.py:55`).
