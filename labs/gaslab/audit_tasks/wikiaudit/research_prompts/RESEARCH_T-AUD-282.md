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

## Topic: input bounds of the wired composition layer (`composition.py`), part 1 of 2

Row: T-AUD-282 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-AUD-282_<date>.<tool>.md.
These are literal values in the code of a petrol five-gas and OBD-II diagnostic tool (model years 1990-2010):
thresholds, typical ranges, constants or input bounds. The code names no primary source for them. Workshop
manuals, SAE J1979/J1930 or OBD documents and analyser makers' guides are the sources wanted.

1. For 1990-2010 petrol OBD-II vehicles, what are the plausible minimum and maximum bounds (in %) for the Mode $06 catalyst monitor margin (`mode06_catalyst_margin_pct`) (RK0228, RK0229)?
2. For 1990-2010 petrol OBD-II vehicles, what are the plausible minimum and maximum bounds (dimensionless ratio) for the Mode $06 catalyst monitor index ratio (`catalyst_index_ratio`) (RK0230, RK0231)?
3. For 1990-2010 petrol OBD-II vehicles, what are the plausible minimum and maximum bounds (in %) for the Mode $06 O2 sensor response margin (`mode06_o2_response_margin_pct`) (RK0240, RK0241)?
4. For 1990-2010 petrol OBD-II vehicles, what are the plausible minimum and maximum percentage differences (%) between measured MAF and calculated airflow at idle and at 2500 rpm (RK0242, RK0243, RK0244, RK0245)?
5. For 1990-2010 petrol OBD-II vehicles, what are the plausible minimum and maximum mass airflow rates (g/s) for measured MAF and calculated airflow at idle and at 2500 rpm (RK0246, RK0248, RK0249, RK0250, RK0251, RK0252, RK0253)?
6. For 1990-2010 petrol OBD-II vehicles, what are the plausible minimum and maximum pressure differences (kPa) between MAP and BARO at key-on engine-off (KOEO) (RK0254, RK0255)?
7. For 1990-2010 petrol OBD-II vehicles, what are the plausible minimum and maximum voltage drops (V) on the OBD-II Data Link Connector (DLC) signal ground (RK0258, RK0259)?
8. For 1990-2010 petrol OBD-II vehicles, what is the plausible minimum fuel rail pressure (kPa) under engine load (RK0266)?

Sources to try first: SAE J1979 (OBD-II diagnostic test modes and Mode $06 scaling), SAE J1962 (OBD-II DLC pinout and ground specifications), Bosch Automotive Handbook, OEM workshop manuals of 1990-2010 petrol cars, and the ASE L1 study guide.

## Claims

| claim_id | source file:line | quantity | value | unit | condition | class | why suspect |
|---|---|---|---|---|---|---|---|
| RK0228 | apps/wired/wired/composition.py:106 | mode06_catalyst_margin_pct | -1000.0 | % | plausible min | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: T-AUD-4s (F-C4-8): apps/ui/ui_payload.py; apps/ui/app.py; apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py |
| RK0229 | apps/wired/wired/composition.py:106 | mode06_catalyst_margin_pct | 100.0 | % | plausible max | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: T-AUD-4s (F-C4-8): apps/ui/ui_payload.py; apps/ui/app.py; apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py |
| RK0230 | apps/wired/wired/composition.py:107 | catalyst_index_ratio | 0.0 | - | plausible min | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: T-AUD-4s (F-C4-8): apps/ui/ui_payload.py; apps/ui/app.py; apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py |
| RK0231 | apps/wired/wired/composition.py:107 | catalyst_index_ratio | 2.0 | - | plausible max | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: T-AUD-4s (F-C4-8): apps/ui/ui_payload.py; apps/ui/app.py; apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py |
| RK0240 | apps/wired/wired/composition.py:112 | mode06_o2_response_margin_pct | 0.0 | % | plausible min | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: T-AUD-4s (F-C4-8): apps/ui/ui_payload.py; apps/ui/app.py; apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py |
| RK0241 | apps/wired/wired/composition.py:112 | mode06_o2_response_margin_pct | 100.0 | % | plausible max | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: T-AUD-4s (F-C4-8): apps/ui/ui_payload.py; apps/ui/app.py; apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py |
| RK0242 | apps/wired/wired/composition.py:113 | maf_actual_calc_delta_pct_idle | -100.0 | % | plausible min | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: T-AUD-4s (F-C4-8): apps/ui/ui_payload.py; apps/ui/app.py; apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py |
| RK0243 | apps/wired/wired/composition.py:113 | maf_actual_calc_delta_pct_idle | 100.0 | % | plausible max | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: T-AUD-4s (F-C4-8): apps/ui/ui_payload.py; apps/ui/app.py; apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py |
| RK0244 | apps/wired/wired/composition.py:114 | maf_actual_calc_delta_pct_2500 | -100.0 | % | plausible min | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: T-AUD-4s (F-C4-8): apps/ui/ui_payload.py; apps/ui/app.py; apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py |
| RK0245 | apps/wired/wired/composition.py:114 | maf_actual_calc_delta_pct_2500 | 100.0 | % | plausible max | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: T-AUD-4s (F-C4-8): apps/ui/ui_payload.py; apps/ui/app.py; apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py |
| RK0246 | apps/wired/wired/composition.py:115 | maf_gps_idle | 0.0 | g/s | plausible min | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: T-AUD-4s (F-C4-8): apps/ui/ui_payload.py; apps/ui/app.py; apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py |
| RK0248 | apps/wired/wired/composition.py:116 | maf_gps_2500 | 0.0 | g/s | plausible min | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: T-AUD-4s (F-C4-8): apps/ui/ui_payload.py; apps/ui/app.py; apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py |
| RK0249 | apps/wired/wired/composition.py:116 | maf_gps_2500 | 500.0 | g/s | plausible max | ANALYSER_SPEC | Differs from OBDLab RK0188 (mass_airflow_gps plausible max 655.35 g/s; cf. RK0080 0-655.35 g/s); T-AUD-23c: covered by the T-AUD-23b wide-input-bounds ruling (PARTLY, no fix); the code cites: T-AUD-4s (F-C4-8): apps/ui/ui_payload.py; apps/ui/app.py; apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py |
| RK0250 | apps/wired/wired/composition.py:117 | calc_airflow_gps_idle | 0.0 | g/s | plausible min | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: T-AUD-4s (F-C4-8): apps/ui/ui_payload.py; apps/ui/app.py; apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py |
| RK0251 | apps/wired/wired/composition.py:117 | calc_airflow_gps_idle | 500.0 | g/s | plausible max | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: T-AUD-4s (F-C4-8): apps/ui/ui_payload.py; apps/ui/app.py; apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py |
| RK0252 | apps/wired/wired/composition.py:118 | calc_airflow_gps_2500 | 0.0 | g/s | plausible min | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: T-AUD-4s (F-C4-8): apps/ui/ui_payload.py; apps/ui/app.py; apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py |
| RK0253 | apps/wired/wired/composition.py:118 | calc_airflow_gps_2500 | 500.0 | g/s | plausible max | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: T-AUD-4s (F-C4-8): apps/ui/ui_payload.py; apps/ui/app.py; apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py |
| RK0254 | apps/wired/wired/composition.py:119 | koeo_map_baro_delta_kpa | 0.0 | kPa | plausible min | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: T-AUD-4s (F-C4-8): apps/ui/ui_payload.py; apps/ui/app.py; apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py |
| RK0255 | apps/wired/wired/composition.py:119 | koeo_map_baro_delta_kpa | 50.0 | kPa | plausible max | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: T-AUD-4s (F-C4-8): apps/ui/ui_payload.py; apps/ui/app.py; apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py |
| RK0258 | apps/wired/wired/composition.py:121 | dlc_signal_ground_drop_v | 0.0 | V | plausible min | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: T-AUD-4s (F-C4-8): apps/ui/ui_payload.py; apps/ui/app.py; apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py |
| RK0259 | apps/wired/wired/composition.py:121 | dlc_signal_ground_drop_v | 5.0 | V | plausible max | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: T-AUD-4s (F-C4-8): apps/ui/ui_payload.py; apps/ui/app.py; apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py |
| RK0266 | apps/wired/wired/composition.py:125 | fuel_rail_pressure_load_kpa | 0.0 | kPa | plausible min | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: T-AUD-4s (F-C4-8): apps/ui/ui_payload.py; apps/ui/app.py; apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py |
