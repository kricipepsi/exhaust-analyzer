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

## Topic: input bounds of the wired composition layer (`composition.py`), part 2 of 2

Row: T-AUD-283 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-AUD-283_<date>.<tool>.md.
These are literal values in the code of a petrol five-gas and OBD-II diagnostic tool (model years 1990-2010): thresholds, typical ranges, constants or input bounds. The code names no primary source for them. Workshop manuals, SAE J1979/J1930 or OBD documents and analyser makers' guides are the sources wanted.

1. (RK0267) For 1990-2010 petrol engines (including port fuel injection and early gasoline direct injection), what is the plausible maximum fuel rail pressure under load in kPa (`fuel_rail_pressure_load_kpa`) given by OEM workshop manuals, SAE J1979, or diagnostic guides?
2. (RK0270, RK0271, RK0272, RK0273) For petrol five-gas exhaust analysis, what are the plausible minimum and maximum tailpipe CO2 percentages at idle (`co2_idle_pct`) and tailpipe O2 elevation percentages (`tailpipe_o2_elevation_pct`)?
3. (RK0274, RK0276, RK0277) For 1990-2010 petrol OBD-II diagnostics, what is the plausible minimum downstream oxygen sensor voltage in volts (`downstream_o2_v`), and what are the plausible minimum and maximum fuel-trim percentage shifts (`propane_trim_shift_pct`) during diagnostic propane enrichment testing?
4. (RK0278, RK0279, RK0280, RK0281, RK0282, RK0283) Under SAE J1979 and OBD-II specifications, what are the plausible minimum and maximum counts of stored DTCs (`stored_dtc_count`), pending DTCs (`pending_dtc_count`), and permanent DTCs (`permanent_dtc_count`)?
5. (RK0284, RK0285) Under SAE J1979 Mode $06 (on-board monitoring test results), what are the plausible minimum and maximum percentage margins (`mode06_min_margin_pct`) relative to pass/fail limits?
6. (RK0286, RK0287, RK0288, RK0289) Under SAE J1979 PID $30 and PID $31, what are the plausible minimum and maximum values for warm-up cycles since DTCs were cleared (`warmup_cycles_since_clear`) and distance traveled since DTCs were cleared in miles (`miles_since_clear`)?
7. (RK0290) Under ISO 3779 and SAE J1979 Mode $09, what is the standard character length of a Vehicle Identification Number (VIN)?

Sources to try first: SAE J1979 (OBD-II diagnostic test modes and PIDs), ISO 3779 (VIN content and structure), Bosch Automotive Handbook, OEM workshop manuals for 1990-2010 petrol cars, MOTOR or MOTOR Age five-gas diagnostic articles, ASE L1 study guide, and analyser makers' application notes (Bosch, Snap-on, AVL, Sensors Inc.).

## Claims

| claim_id | source file:line | quantity | value | unit | condition | class | why suspect |
|---|---|---|---|---|---|---|---|
| RK0267 | apps/wired/wired/composition.py:125 | fuel_rail_pressure_load_kpa | 250000.0 | kPa | plausible max | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: T-AUD-4s (F-C4-8): apps/ui/ui_payload.py; apps/ui/app.py; apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py |
| RK0270 | apps/wired/wired/composition.py:127 | co2_idle_pct | 0.0 | % | plausible min | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: T-AUD-4s (F-C4-8): apps/ui/ui_payload.py; apps/ui/app.py; apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py |
| RK0271 | apps/wired/wired/composition.py:127 | co2_idle_pct | 22.0 | % | plausible max | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: T-AUD-4s (F-C4-8): apps/ui/ui_payload.py; apps/ui/app.py; apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py |
| RK0272 | apps/wired/wired/composition.py:128 | tailpipe_o2_elevation_pct | 0.0 | % | plausible min | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: T-AUD-4s (F-C4-8): apps/ui/ui_payload.py; apps/ui/app.py; apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py |
| RK0273 | apps/wired/wired/composition.py:128 | tailpipe_o2_elevation_pct | 22.0 | % | plausible max | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: T-AUD-4s (F-C4-8): apps/ui/ui_payload.py; apps/ui/app.py; apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py |
| RK0274 | apps/wired/wired/composition.py:129 | downstream_o2_v | 0.0 | V | plausible min | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: T-AUD-4s (F-C4-8): apps/ui/ui_payload.py; apps/ui/app.py; apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py |
| RK0276 | apps/wired/wired/composition.py:130 | propane_trim_shift_pct | -100.0 | % | plausible min | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: T-AUD-4s (F-C4-8): apps/ui/ui_payload.py; apps/ui/app.py; apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py |
| RK0277 | apps/wired/wired/composition.py:130 | propane_trim_shift_pct | 100.0 | % | plausible max | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: T-AUD-4s (F-C4-8): apps/ui/ui_payload.py; apps/ui/app.py; apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py |
| RK0278 | apps/wired/wired/composition.py:131 | stored_dtc_count | 0 | DTCs | plausible min | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: T-AUD-4s (F-C4-8): apps/ui/ui_payload.py; apps/ui/app.py; apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py |
| RK0279 | apps/wired/wired/composition.py:131 | stored_dtc_count | 100 | DTCs | plausible max | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: T-AUD-4s (F-C4-8): apps/ui/ui_payload.py; apps/ui/app.py; apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py |
| RK0280 | apps/wired/wired/composition.py:132 | pending_dtc_count | 0 | DTCs | plausible min | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: T-AUD-4s (F-C4-8): apps/ui/ui_payload.py; apps/ui/app.py; apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py |
| RK0281 | apps/wired/wired/composition.py:132 | pending_dtc_count | 100 | DTCs | plausible max | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: T-AUD-4s (F-C4-8): apps/ui/ui_payload.py; apps/ui/app.py; apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py |
| RK0282 | apps/wired/wired/composition.py:133 | permanent_dtc_count | 0 | DTCs | plausible min | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: T-AUD-4s (F-C4-8): apps/ui/ui_payload.py; apps/ui/app.py; apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py |
| RK0283 | apps/wired/wired/composition.py:133 | permanent_dtc_count | 100 | DTCs | plausible max | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: T-AUD-4s (F-C4-8): apps/ui/ui_payload.py; apps/ui/app.py; apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py |
| RK0284 | apps/wired/wired/composition.py:134 | mode06_min_margin_pct | -100.0 | % | plausible min | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: T-AUD-4s (F-C4-8): apps/ui/ui_payload.py; apps/ui/app.py; apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py |
| RK0285 | apps/wired/wired/composition.py:134 | mode06_min_margin_pct | 100.0 | % | plausible max | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: T-AUD-4s (F-C4-8): apps/ui/ui_payload.py; apps/ui/app.py; apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py |
| RK0286 | apps/wired/wired/composition.py:135 | warmup_cycles_since_clear | 0 | cycles | plausible min | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: T-AUD-4s (F-C4-8): apps/ui/ui_payload.py; apps/ui/app.py; apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py |
| RK0287 | apps/wired/wired/composition.py:135 | warmup_cycles_since_clear | 255 | cycles | plausible max | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: T-AUD-4s (F-C4-8): apps/ui/ui_payload.py; apps/ui/app.py; apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py |
| RK0288 | apps/wired/wired/composition.py:136 | miles_since_clear | 0 | miles | plausible min | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: T-AUD-4s (F-C4-8): apps/ui/ui_payload.py; apps/ui/app.py; apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py |
| RK0289 | apps/wired/wired/composition.py:136 | miles_since_clear | 65535 | miles | plausible max | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: T-AUD-4s (F-C4-8): apps/ui/ui_payload.py; apps/ui/app.py; apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py |
| RK0290 | apps/wired/wired/composition.py:423 | VIN length | 17 | characters | ISO 3779 VIN | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22) |
