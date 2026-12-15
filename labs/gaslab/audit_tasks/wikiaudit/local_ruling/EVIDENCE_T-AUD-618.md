# EVIDENCE T-AUD-618 — research answers 14-19 ruled, 2026-12-13

Answers: `C:/4DApp/external_research/answers/14.answer.md` .. `19.answer.md` (Perplexity, operator 2026-12-13).
Extraction (evidence-verifier, haiku): `C:/4DApp/recheck/scratch/answers_20261213/ext_A.md` (14, 15, 16, 19),
`ext_B.md` (17, 18). 55 RULINGS anchors ruled (tags `T-AUD-618` in RULINGS.csv): CONFIRMED 2, CONTRADICTED 1,
DESIGN_PARAMETER 1, PARTLY 26, OPEN 25 (no source value; notes name the answer and any counter-lead).

## Prompt 19: Mode $06 OBDMIDs (not RULINGS anchors; code in `labs/dtclab`)

Source: SAE J1979 / ISO 15031-5 OBDMID table (PRIMARY_STANDARD, as quoted in the answer), maker tables (Chrysler
2007-2010, GM) as TRADE leads.

| MID | tool name (`dtclab/config/mode_06_hex_dictionary.json`, `docs/DTC_VOCABULARY.md` §13.2-13.3) | verdict | standard |
|---|---|---|---|
| $00 | Comprehensive Component Monitor (prompt wording; not in the JSON) | CONTRADICTED | "OBD Monitor IDs supported ($01 - $20)": a support bitmap, no test |
| $13 | Fuel System Rail Pressure (JSON), fuel-trim limit (other files) | CONTRADICTED | $11-$1F "ISO/SAE reserved" |
| $71 | Secondary Air Injection | CONFIRMED | "Secondary Air Monitor 1"; boost control is not in the table |
| $81/$82 | Fuel Rail Pressure GDI Bank 1/2, TID $83 HPFP duty | PARTLY | "Fuel System Monitor Bank 1/2", any injection type; TIDs maker-defined |
| $E1 | Thermostat / Cooling, TID $80 warm-up time | CONTRADICTED | $E1-$FF "Vehicle manufacturer defined OBDMIDs"; Chrysler uses $E1 for EVAP |

Fix row: T-AUD-619 (dictionary, vocabulary §13.2/§13.3, test `test_t_aud_602_real_dictionary_j1979_names`, and the
consumers that route on $13, $81/$82 and $E1).
