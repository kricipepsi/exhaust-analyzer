# RULING — answer to RESEARCH_SOURCING_20261207b (Cowork, 2026-12-08)

Answer: Gemini, `C:/4DApp/external_research/answers/sourcing_20261207b.gemini.md` and `.csv` (6 claims, all
present). Read by Cowork from the 5 KB CSV (short; no Haiku pass). No live web: no quote is checked word for word.

| Claim | Answer | Ruling | Row |
|---|---|---|---|
| VD0011 PRD:61 VDS 4–9 (ISO 3779) | CONFIRMED, PRIMARY_STANDARD (ISO 3779:2009: "The VDS ... shall consist of six characters") | Stands. | T-AUD-209 closed |
| NW0183 DNALab wiki 93:25 VDS 4–8 | CONTRADICTED for ISO 3779; 49 CFR 565.15 gives 4–8 + check digit 9 | The line speaks of North America, where 4–8 is right; it now names both standards. | T-AUD-254 |
| VD0016 PRD:65 low-volume identifier 12–13 (SAE J853) | CONTRADICTED, PRIMARY_LAW (49 CFR 565.15: "positions twelve through fourteen (12-14)"); SAE J853 cancelled 2009 | PRD to 12–14; the code and HLD/LLD/BDD (VD0148, VD0211, VD0380) already say 12–14. | T-AUD-255 |
| VK0024 `cylinder_heuristic.py:134-139` I6 for every numeric BMW code with 2.0 < disp < 4.0 | CONTRADICTED, OEM (BMW Group Classic: E30 M3 "2.3 litre four-cylinder engine ... (S14B23)") | The band rule is wrong: I4 and I6 both exist in it. Fix in code (lane, tier 2). The answer's note says the third digit of a BMW numeric type code is the cylinder count (234 = 2.3 L 4-cyl, 206 = 2.0 L 6-cyl); this agrees with my knowledge (256S5 = M54B25 I6) but is not quoted, so the fix uses it only where the digit is 4, 6, 8 or 12-cylinder-consistent and keeps the displacement result otherwise. MEASURED on the TecDoc 1Q2019 extract: 54 of 54 BMW numeric codes right after the fix (38 before). | T-AUD-214 |
| VK0090 `overlay/switches.py:27` year >= 2001 + GDI/port → WIDEBAND_AFR | CONTRADICTED, OEM + PRIMARY_LAW (Ford 2012 MY Fiesta OBD summary: switching upstream HO2S; CARB 13 CCR 1968.2) | **Revised after the survey (`C:/4DApp/recheck/scratch/survey_T-AUD-215.md`):** keep the rule as a default. MEASURED in `vinlab/data/vref.db`: 1236 of 1308 engines carry no o2_type hint, so the rule decides almost every 2001+ decode; of hinted engines with my_start >= 2000, 47 are WB and 5 NB. Removing the rule (default NARROWBAND) would be right for about 5 of 52. The source disproves the stated reason ("wideband became standard ~2001"), not the default: comment and LLD:197 now say so. First ruling (remove the rule) withdrawn. Lost: an UNKNOWN sensor type (cross-lab contract change; no finding asks for it). | T-AUD-215 |
| CW0163 COMLab wiki 04:51-52 narrowband about 2001–2011 | UNSOURCED (NTK: switching zirconia most common during Euro 5; no fleet period stated) | No change; T-AUD-215 does not rely on it. | none |

