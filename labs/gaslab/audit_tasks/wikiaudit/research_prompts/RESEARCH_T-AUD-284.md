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

## Topic: UI input bounds (`apps/ui/ui_payload.py`)

Row: T-AUD-284 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-AUD-284_<date>.<tool>.md.
These claims are literal values in the code of a petrol five-gas and OBD-II diagnostic tool (model years 1990-2010): thresholds, typical ranges, constants or input bounds. The code names no primary source for them, and workshop manuals, SAE J1979/J1930 or OBD documents and analyser makers' guides are the sources wanted.

1. What minimum and maximum input measurement ranges do petrol exhaust-gas analyser standards or analyser specifications give for CO, CO2, HC, O2, NOx, and lambda (RK0359, RK0360, RK0361, RK0363, RK0364, RK0366, RK0367, RK0368)?
2. What maximum HC and minimum/maximum CO measurement input bounds do petrol exhaust-gas analyser specifications give for exhaust-gas delta inputs (RK0417, RK0418, RK0419)?
3. What minimum and maximum input voltage range for a narrowband zirconia O2 sensor and air-fuel ratio (AFR) range for a wideband O2 sensor on petrol engines are stated by sensor makers or SAE J1979 (RK0404, RK0405, RK0408, RK0409)?
4. What minimum and maximum scaling limits does SAE J1979 define for OBD-II freeze-frame fuel trim and fuel tank level inputs on petrol vehicles (RK0387, RK0388, RK0402, RK0403)?
5. What minimum and maximum scaling limits does SAE J1979 define for OBD-II freeze-frame vehicle speed, ignition timing advance, and engine runtime inputs on petrol vehicles (RK0390, RK0391, RK0392, RK0401)?
6. What minimum and maximum percentage margin range is defined or documented for OBD-II Mode $06 on-board monitoring test result margins on petrol vehicles (RK0447, RK0448)?

Sources to try first: SAE J1979 (ISO 15031-5) and SAE J1930, OIML R 99 / ISO 3930 and BAR-97 exhaust-gas analyser specifications, Bosch Automotive Handbook and Bosch/NGK oxygen sensor datasheets, and analyser makers' application notes (Bosch, Snap-on, AVL, Sensors Inc.).

## Claims

| claim_id | source file:line | quantity | value | unit | condition | class | why suspect |
|---|---|---|---|---|---|---|---|
| RK0359 | apps/ui/ui_payload.py:15 | GAS_CO_MIN | 0.0 | % | input min | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: apps/ui/4DLab_UI_FieldMap.md §5 |
| RK0360 | apps/ui/ui_payload.py:16 | GAS_CO_MAX | 15.0 | % | input max | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: apps/ui/4DLab_UI_FieldMap.md §5 |
| RK0361 | apps/ui/ui_payload.py:17 | GAS_CO2_MIN | 0.0 | % | input min | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: apps/ui/4DLab_UI_FieldMap.md §5 |
| RK0363 | apps/ui/ui_payload.py:20 | GAS_HC_MAX | 20000 | ppm | input max | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: apps/ui/4DLab_UI_FieldMap.md §5 |
| RK0364 | apps/ui/ui_payload.py:21 | GAS_O2_MIN | 0.0 | % | input min | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: apps/ui/4DLab_UI_FieldMap.md §5 |
| RK0366 | apps/ui/ui_payload.py:24 | GAS_NOX_MAX | 5000 | ppm | input max | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: apps/ui/4DLab_UI_FieldMap.md §5 |
| RK0367 | apps/ui/ui_payload.py:25 | GAS_LAMBDA_MIN | 0.500 | - | input min | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: apps/ui/4DLab_UI_FieldMap.md §5 |
| RK0368 | apps/ui/ui_payload.py:26 | GAS_LAMBDA_MAX | 2.000 | - | input max | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: apps/ui/4DLab_UI_FieldMap.md §5 |
| RK0387 | apps/ui/ui_payload.py:47 | FF_TRIM_MIN | -100.0 | % | input min | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: apps/ui/4DLab_UI_FieldMap.md §10 |
| RK0388 | apps/ui/ui_payload.py:48 | FF_TRIM_MAX | 99.22 | % | input max | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: apps/ui/4DLab_UI_FieldMap.md §10 |
| RK0390 | apps/ui/ui_payload.py:52 | FF_SPEED_MAX | 255 | km/h | input max | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: apps/ui/4DLab_UI_FieldMap.md §10 |
| RK0391 | apps/ui/ui_payload.py:53 | FF_IGNITION_MIN | -64.0 | deg BTDC | input min | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: apps/ui/4DLab_UI_FieldMap.md §10 |
| RK0392 | apps/ui/ui_payload.py:54 | FF_IGNITION_MAX | 63.5 | deg BTDC | input max | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: apps/ui/4DLab_UI_FieldMap.md §10 |
| RK0401 | apps/ui/ui_payload.py:64 | FF_RUNTIME_MAX | 65535 | s | input max | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: apps/ui/4DLab_UI_FieldMap.md §10 |
| RK0402 | apps/ui/ui_payload.py:65 | FF_FUEL_LEVEL_MIN | 0.0 | % | input min | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: apps/ui/4DLab_UI_FieldMap.md §10 |
| RK0403 | apps/ui/ui_payload.py:66 | FF_FUEL_LEVEL_MAX | 100.0 | % | input max | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: apps/ui/4DLab_UI_FieldMap.md §10 |
| RK0404 | apps/ui/ui_payload.py:68 | UPSTREAM_O2_NARROWBAND_MIN | 0.0 | V | input min | ANALYSER_SPEC | Differs from OBDLab RK0015 (narrowband O2 minimum valid voltage 0.10 V in o2_normalizer.py); T-AUD-23c: covered by the T-AUD-23b wide-input-bounds ruling (PARTLY, no fix); the code cites: apps/ui/4DLab_UI_FieldMap.md §7 |
| RK0405 | apps/ui/ui_payload.py:69 | UPSTREAM_O2_NARROWBAND_MAX | 1.0 | V | input max | ANALYSER_SPEC | Differs from OBDLab RK0016 (narrowband O2 maximum valid voltage 0.90 V in o2_normalizer.py); T-AUD-23c: covered by the T-AUD-23b wide-input-bounds ruling (PARTLY, no fix); the code cites: apps/ui/4DLab_UI_FieldMap.md §7 |
| RK0408 | apps/ui/ui_payload.py:72 | UPSTREAM_O2_WIDEBAND_AFR_MIN | 10.0 | AFR | input min | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: apps/ui/4DLab_UI_FieldMap.md §7 |
| RK0409 | apps/ui/ui_payload.py:73 | UPSTREAM_O2_WIDEBAND_AFR_MAX | 20.0 | AFR | input max | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: apps/ui/4DLab_UI_FieldMap.md §7 |
| RK0417 | apps/ui/ui_payload.py:82 | ADV_DELTA_HC_MAX | 20000 | ppm | input max | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: apps/ui/4DLab_UI_FieldMap.md §9; apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py |
| RK0418 | apps/ui/ui_payload.py:83 | ADV_DELTA_CO_MIN | 0.0 | % | input min | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: apps/ui/4DLab_UI_FieldMap.md §9; apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py |
| RK0419 | apps/ui/ui_payload.py:84 | ADV_DELTA_CO_MAX | 15.0 | % | input max | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: apps/ui/4DLab_UI_FieldMap.md §9; apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py |
| RK0447 | apps/ui/ui_payload.py:425 | mode06_margin_pct | -100.0 | % | tooltip min | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: apps/wired/ship_tasks/reports/SHIP_UI_CONTRACT_2026-07-07.md |
| RK0448 | apps/ui/ui_payload.py:426 | mode06_margin_pct | 100.0 | % | tooltip max | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: apps/wired/ship_tasks/reports/SHIP_UI_CONTRACT_2026-07-07.md |
