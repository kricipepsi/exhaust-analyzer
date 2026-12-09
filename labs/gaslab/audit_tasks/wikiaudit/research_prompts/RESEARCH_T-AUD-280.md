# Fact check: diagnostic values for petrol-engine exhaust-gas analysis

You are a research assistant with web search. Check each claim in the table at the end of this prompt against
published sources. The claims come from the knowledge base of a petrol-engine diagnostic tool. The tool reads an
exhaust-gas analyser (CO, CO2, HC, O2, lambda) and OBD-II data, and names the likely fault. Each claim is a number:
a legal limit, a diagnostic threshold, a typical range, a constant or a rule of thumb. An earlier audit flagged each
claim as suspect. The column `why suspect` gives the reason.

## What to do for each claim

1. Read the claim: its quantity, value, unit and condition.
2. Search for a source that states the value for the same quantity and the same condition.
3. Prefer sources in this order:
   - `PRIMARY_LAW`: a statute, directive or regulation (EU, UNECE, US CFR, UK MOT law);
   - `PRIMARY_REGULATOR`: a regulator's own manual (DVSA MOT inspection manual, EPA, CARB, a ministry);
   - `PRIMARY_STANDARD`: SAE, ISO or OIML text, or its official abstract or scope page;
   - `OEM`: a vehicle maker or a sensor maker (Bosch, Denso, NGK);
   - `ACADEMIC`: a peer-reviewed paper or a university textbook;
   - `TRADE`: an analyser maker or trade training;
   - `SECONDARY`: Wikipedia, forums, blogs.
4. A legal limit is `CONFIRMED` or `CONTRADICTED` only by a `PRIMARY_*` source. Otherwise give `PARTLY` or
   `UNSOURCED`.
5. Copy a quote from the source, word for word. The quote must be at least 12 characters long. It must contain the
   value or the words that decide the verdict. Do not paraphrase a quote. Do not join two passages into one quote.
6. Give the exact URL of the page or PDF that holds the quote. Do not give a search-results URL or a home page.
7. Give one verdict:
   - `CONFIRMED`: the source states the same value for the same quantity and condition. A value inside 20 % of it, in
     the same direction, also counts;
   - `CONTRADICTED`: the source gives a different value for the same quantity and condition. A threshold inside the
     healthy band that the source states is also `CONTRADICTED`;
   - `PARTLY`: the value is right, but its condition or attribution is wrong. A source that supports the direction
     but gives a boundary more than 20 % away also gives `PARTLY`;
   - `CITATION_WRONG`: the source that the claim cites does not state the claim;
   - `UNSOURCED`: no source decides the claim after three searches.
8. If the verdict is not `CONFIRMED`, put the source's own value in `source_value`.
9. If two sources disagree, give the verdict that the stronger source supports. Name both sources in `note`.

## Rules

- Do not guess. A value from your own memory is not a source. If no source states a value that you know, write
  `UNSOURCED`. Put your known value in `note` with the words "unverified memory".
- Do not use a source that only repeats the claim without its own evidence. A page that copies this knowledge base
  is an example.
- Do not change a claim. Judge it as written.
- Use metric units in `source_value`. If the source uses other units, give both.
- Check all claims in the table. Do not stop early.

## Answer format

Give one CSV block, with this header and one row for each claim, in table order. Quote every field that contains a
comma or a quotation mark. Write nothing before the CSV block. After the CSV block, write one list named
`Disputes`: one line for each claim where two sources disagree.

```csv
claim_id,verdict,source_url,source_kind,source_title,quote,source_value,note
```

- `note`: for `UNSOURCED`, the three search queries that you used. For a `TRADE` or `SECONDARY` source, the words
  "trade source" or "secondary source". Otherwise one sentence or empty.

## Topic: OBDLab sensor and PID bounds (`physical_sensor_bounds.json`, payload)

Row: T-AUD-280 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-AUD-280_<date>.<tool>.md.
These are literal values in the code of a petrol five-gas and OBD-II diagnostic tool (model years 1990-2010): thresholds, typical ranges, constants or input bounds for sensor and PID validation. The code names no primary source for them (citing only an internal wiki). Workshop manuals, SAE J1979/J1930 or OBD documents and analyser makers' guides are the sources wanted.

1. For petrol narrowband zirconia O2 sensors, what minimum and maximum valid operating voltages does a primary or OEM source state (RK0015, RK0016)?
2. For petrol passenger cars (1990-2010), what plausible minimum and maximum engine speed bounds (rpm) does an OBD-II or OEM workshop source state (RK0181, RK0182)?
3. Under SAE J1979 OBD-II and OEM petrol engine specifications, what valid schema and plausible min/max temperature ranges (°C) are given for engine coolant temperature (RK0078, RK0183, RK0184) and intake air temperature (RK0088, RK0203)?
4. Under SAE J1979 OBD-II, what valid schema and plausible min/max percentage ranges (%) are defined for calculated engine load (RK0079, RK0185, RK0186) and throttle position (RK0089, RK0205, RK0206)?
5. Under SAE J1979 OBD-II (PID $10), what valid schema and plausible min/max mass airflow bounds (g/s) are specified for petrol engines (RK0080, RK0187, RK0188)?
6. Under SAE J1979 OBD-II, what valid schema and plausible min/max manifold pressure or vacuum bounds (kPa) are specified for petrol engines (RK0081, RK0189, RK0190)?
7. Under SAE J1979 OBD-II, what nominal percentage range (%) is specified for short-term fuel trim (`SHRTFT1`) versus a rail or fault sentinel (RK0193)?
8. Under SAE J1979 OBD-II (PID $42) and OEM electrical specifications for petrol passenger vehicles, what valid schema and plausible min/max control module voltage bounds (V) are given (RK0091, RK0207, RK0208)?

Sources to try first: SAE J1979 / ISO 15031-5 (E/E Diagnostic Test Modes), SAE J1930, the Bosch Automotive Handbook, OEM workshop manuals of 1990-2010 petrol cars, and the ASE L1 Advanced Engine Performance Specialist study guide.

## Claims

| claim_id | source file:line | quantity | value | unit | condition | class | why suspect |
|---|---|---|---|---|---|---|---|
| RK0015 | labs/obdlab/obdlab/core/o2_normalizer.py:33 | narrowband O2 minimum valid voltage | 0.10 | V | minimum valid narrowband O2 voltage | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §11.1 |
| RK0016 | labs/obdlab/obdlab/core/o2_normalizer.py:34 | narrowband O2 maximum valid voltage | 0.90 | V | maximum valid narrowband O2 voltage | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §11.1 |
| RK0078 | labs/obdlab/obdlab/schemas/payload.py:41 | coolant_temp_c valid range | -40 - 140 | °C | schema bounds | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §3.1 |
| RK0079 | labs/obdlab/obdlab/schemas/payload.py:44 | calculated_engine_load_pct valid range | 0 - 100 | % | schema bounds | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §3.1 |
| RK0080 | labs/obdlab/obdlab/schemas/payload.py:47 | mass_airflow_gps valid range | 0 - 655.35 | g/s | schema bounds | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §3.1 |
| RK0081 | labs/obdlab/obdlab/schemas/payload.py:50 | manifold_vacuum_kpa valid range | 0 - 255 | kPa | schema bounds | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §3.1 |
| RK0088 | labs/obdlab/obdlab/schemas/payload.py:106 | intake_air_temp_c schema bounds | -40 - 140 | °C | schema bounds | ANALYSER_SPEC | OBDLab_KG_Wiki.md §3.1 specifies -40 to 80°C for intake_air_temp_c (cf. CK0186); T-AUD-23c: covered by the T-AUD-23b wide-input-bounds ruling (PARTLY, no fix); the code cites: OBDLab_KG_Wiki.md §3.1 |
| RK0089 | labs/obdlab/obdlab/schemas/payload.py:109 | throttle_pos_pct valid range | 0 - 100 | % | schema bounds | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §3.1 |
| RK0091 | labs/obdlab/obdlab/schemas/payload.py:112 | control_module_voltage_v valid range | 0 - 18 | V | schema bounds | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §3.1 |
| RK0181 | labs/obdlab/obdlab/config/physical_sensor_bounds.json:5 | engine_rpm | 0 | rpm | plausible min | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §3.1 |
| RK0182 | labs/obdlab/obdlab/config/physical_sensor_bounds.json:6 | engine_rpm | 8000 | rpm | plausible max | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §3.1 |
| RK0183 | labs/obdlab/obdlab/config/physical_sensor_bounds.json:10 | coolant_temp_c | -40.0 | °C | plausible min | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §3.1 |
| RK0184 | labs/obdlab/obdlab/config/physical_sensor_bounds.json:11 | coolant_temp_c | 140.0 | °C | plausible max | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §3.1 |
| RK0185 | labs/obdlab/obdlab/config/physical_sensor_bounds.json:15 | calculated_engine_load_pct | 0.0 | % | plausible min | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §3.1 |
| RK0186 | labs/obdlab/obdlab/config/physical_sensor_bounds.json:16 | calculated_engine_load_pct | 100.0 | % | plausible max | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §3.1 |
| RK0187 | labs/obdlab/obdlab/config/physical_sensor_bounds.json:20 | mass_airflow_gps | 0.0 | g/s | plausible min | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §3.1 |
| RK0188 | labs/obdlab/obdlab/config/physical_sensor_bounds.json:21 | mass_airflow_gps | 655.35 | g/s | plausible max | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §3.1 |
| RK0189 | labs/obdlab/obdlab/config/physical_sensor_bounds.json:25 | manifold_vacuum_kpa | 0.0 | kPa | plausible min | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §3.1 |
| RK0190 | labs/obdlab/obdlab/config/physical_sensor_bounds.json:26 | manifold_vacuum_kpa | 255.0 | kPa | plausible max | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §3.1 |
| RK0193 | labs/obdlab/obdlab/config/physical_sensor_bounds.json:33 | shrtft1 SAE J1979 nominal range | -100 - 99.22 | % | note on OBD nominal vs rail sentinel | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §3.1 |
| RK0203 | labs/obdlab/obdlab/config/physical_sensor_bounds.json:54 | intake_air_temp_c | -40.0 | °C | plausible min | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §3.1 |
| RK0205 | labs/obdlab/obdlab/config/physical_sensor_bounds.json:59 | throttle_pos_pct | 0.0 | % | plausible min | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §3.1 |
| RK0206 | labs/obdlab/obdlab/config/physical_sensor_bounds.json:60 | throttle_pos_pct | 100.0 | % | plausible max | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §3.1 |
| RK0207 | labs/obdlab/obdlab/config/physical_sensor_bounds.json:64 | control_module_voltage_v | 0.0 | V | plausible min | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §3.1 |
| RK0208 | labs/obdlab/obdlab/config/physical_sensor_bounds.json:65 | control_module_voltage_v | 18.0 | V | plausible max | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §3.1 |
