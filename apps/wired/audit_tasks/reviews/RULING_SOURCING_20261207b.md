# RULING — answer to RESEARCH_SOURCING_20261207b (Cowork, 2026-12-08)

Answer: Gemini, `C:/4DApp/external_research/answers/sourcing_20261207b.gemini.md` and `.csv` (6 claims, all
present). Read by Cowork from the 5 KB CSV (short; no Haiku pass). No live web: no quote is checked word for word.

| Claim | Answer | Ruling | Row |
|---|---|---|---|
| VD0011 PRD:61 VDS 4–9 (ISO 3779) | CONFIRMED, PRIMARY_STANDARD (ISO 3779:2009: "The VDS ... shall consist of six characters") | Stands. | T-AUD-209 closed |
| NW0183 DNALab wiki 93:25 VDS 4–8 | CONTRADICTED for ISO 3779; 49 CFR 565.15 gives 4–8 + check digit 9 | The line speaks of North America, where 4–8 is right; it now names both standards. | T-AUD-254 |
| VD0016 PRD:65 low-volume identifier 12–13 (SAE J853) | CONTRADICTED, PRIMARY_LAW (49 CFR 565.15: "positions twelve through fourteen (12-14)"); SAE J853 cancelled 2009 | PRD to 12–14; the code and HLD/LLD/BDD (VD0148, VD0211, VD0380) already say 12–14. | T-AUD-255 |
| VK0024 `cylinder_heuristic.py:134-139` I6 for every numeric BMW code with 2.0 < disp < 4.0 | CONTRADICTED, OEM (BMW Group Classic: E30 M3 "2.3 litre four-cylinder engine ... (S14B23)") | The band rule is wrong: I4 and I6 both exist in it. Fix in code (lane, tier 2). The answer's note says the third digit of a BMW numeric type code is the cylinder count (234 = 2.3 L 4-cyl, 206 = 2.0 L 6-cyl); this agrees with my knowledge (256S5 = M54B25 I6) but is not quoted, so the fix uses it only where the digit is 4, 6, 8 or 12-cylinder-consistent and keeps the displacement result otherwise. | T-AUD-214 |
| VK0090 `overlay/switches.py:27` year >= 2001 + GDI/port → WIDEBAND_AFR | CONTRADICTED, OEM + PRIMARY_LAW (Ford 2012 MY Fiesta OBD summary: switching upstream HO2S; CARB 13 CCR 1968.2) | The year rule has no source and a counter-example; remove it. With no vref.db hint the result falls to the existing NARROWBAND default. This changes GASLab's wideband calibration input for every 2001+ car without a hint, so the row measures the corpus impact first (lane, tier 2, survey). | T-AUD-215 |
| CW0163 COMLab wiki 04:51-52 narrowband about 2001–2011 | UNSOURCED (NTK: switching zirconia most common during Euro 5; no fleet period stated) | No change; T-AUD-215 does not rely on it. | none |

Lost alternative for VK0090: keep the year rule until a cutoff year is sourced. It loses because the rule asserts a
fact two OEM/law sources contradict, and a wrong WIDEBAND_AFR input moves the O2_SENSOR_BIASED_HIGH bounds.
