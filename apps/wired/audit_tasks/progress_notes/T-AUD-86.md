# T-AUD-86 — G9 ruling (Windows Cowork inline, 2026-12-06; cranking no-start CO2, P055 P056)

Why "contested" settles: the deciding value already agrees with the wiki. GASLab `_cranking_state`
(`labs/gaslab/gaslab/rule_engine.py`, "co2 < 5.0 -> LEAN_MISFIRE", else INCOMPLETE_COMBUSTION; co2 >= 8.0 is
SAMPLE_INVALID) sets INCOMPLETE_COMBUSTION at 5.0 <= CO2 < 8.0, the same as wiki W0351 (GAS_WIKI §4.14) and the vocab
boundary (GAS_VOCABULARY §10.3 total_quench.max 5.0); `test_cranking_classify.py` pins 5.0 and 7.99. ERR-NS-002 and
ERR-NS-004 route on that state, so only their texts disagree.
- P055 ERR-NS-002/ERR-NS-004 text "depressed CO2 (3-6%)" (`kg/non_starter.json` ERR-NS-002 headline,
  `global_fault_registry.json` both `ui_diagnostic_string`/headline copies). Choice: "CO2 5-8 %". Fix side: code
  (text). Lost: keep 3-6 (3-5 % routes to LEAN_MISFIRE; 6-8 % routes here but the text excludes it); widen the gate
  to 3-8 (moves the vocab total_quench boundary and the LEAN_MISFIRE split, no source).
- P056 ERR-NS-004 example vector "CO2 depressed (4 %), O2 high (16 %), lambda lean (1.35)" (`kg/non_starter.json`).
  Choice: "CO2 depressed (5-8 %)"; O2 and lambda keep their words but lose the numbers ("O2 high", "lambda lean"):
  a crank sample is the burned gas diluted by unburned air, so O2 falls as CO2 rises, and no fetched source gives
  the O2 or lambda at CO2 5-8 %. The same applies to the ERR-NS-002/004 texts "O2 high (12-18 %)" and "lambda lean (1.20-1.50)" (amended by
  T-AUD-87 when the registry copies were found). Lost: new
  O2/lambda numbers from a dilution estimate (unsourced).
- T-AUD-87 (the fix) finds every copy by grep for "3-6%", "(4 %)", "12-18%" in the ERR-NS-002/004 entries; the KG
  `mechanical_failure_mode` cap is 280 characters.
