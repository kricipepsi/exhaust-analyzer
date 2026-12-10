# REVIEW T-AUD-371 — Windows Cowork, 2026-12-10 (inline, tier 1, register)

**Verdict: ACCEPT (score 1).** CK0592 (OV-001 ect_c >= 108 °C) was set OPEN in T-AUD-349 because paper P0040's title
says "gasoline/ethanol blends"; T-AUD-359 found its only test fuel is E10 (Table 1, `papers_fuel.csv`: P0040 petrol),
petrol under the petrol-only rule. The quoted measurement (coolant outlet 110 °C raises knock, line 203 of the converted
paper) is from that E10 engine, so the implementer's PARTLY verdict is restored.
Hand merge (ruling.py merge refuses a repeat), same form as merge writes: `local_ruling/source_map_papers.csv` P0040 ->
S099 (tier B, ACADEMIC, Guo et al. 2020, Fuel, doi 10.1016/j.fuel.2020.118153); `sources/S099.md` excerpt (quote located
in the converted text, whitespace collapsed); `sources.csv` S099; `verdicts.csv` CK0592 PARTLY S099. Facts rebuilt:
OPEN 1193 -> 1192, PARTLY 266 -> 267; `facts.py check` OK; `check_verdicts.py --scope scope/T-AUD-371.txt` VERDICTS OK.
