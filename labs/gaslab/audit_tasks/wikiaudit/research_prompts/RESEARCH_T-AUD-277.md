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

## Topic: COMLab analyser and input bounds (ingestion, power-loss analytics)

Row: T-AUD-277 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-AUD-277_<date>.<tool>.md.

These claims are literal values in the code of a petrol five-gas and OBD-II diagnostic tool (model years 1990-2010): thresholds, typical ranges, constants, or input bounds. The code names no primary source for them. Workshop manuals, SAE J1979/J1930 or OBD documents, and analyser makers' guides are the sources wanted.

1. What is the exact unit conversion factor between percent by volume (% vol) and parts per million (ppm) for exhaust-gas concentration measurements in petrol five-gas analysis (CK0024)?
2. For a narrowband zirconia oxygen (O2) sensor on a 1990-2010 petrol engine, what are the low and high voltage bounds of the stoichiometric switching window, and what is the valid narrowband O2 sensor voltage range reported in OBD-II freeze-frame data (CK0045, CK0046, CK0173)?
3. What is the required character length of a Vehicle Identification Number (VIN) specified by ISO 3779 (CK0151)?
4. What valid control-module (system/battery) voltage range does SAE J1979 or OEM OBD-II documentation specify for live-data input validation on 1990-2010 petrol vehicles (CK0180)?
5. What mass air flow (MAF) measurement range is defined for SAE J1979 PID $10 on petrol vehicles (CK0183)?
6. What engine coolant temperature (ECT) measurement range is defined by SAE J1979 or OEM OBD-II specifications for live-data input validation on 1990-2010 petrol vehicles (CK0185)?
7. What valid ECU-perceived lambda (air-fuel equivalence ratio) range is specified for normalized OBD-II lambda data on 1990-2010 petrol vehicles (CK0188)?
8. What standard PCM/ECU sensor reference supply voltage is specified for P06XX sensor reference circuits in 1990-2010 petrol vehicle workshop manuals or OBD-II documentation (CK1589)?

Sources to try first: SAE J1979 (ISO 15031-5) and SAE J1930, ISO 3779, the Bosch Automotive Handbook, OEM workshop manuals of 1990-2010 petrol cars, the ASE L1 study guide, and analyser makers' application notes (Bosch, Snap-on, AVL, Sensors Inc.).

## Claims

| claim_id | source file:line | quantity | value | unit | condition | class | why suspect |
|---|---|---|---|---|---|---|---|
| CK0024 | labs/comlab/comlab/analytics/delta_engine.py:373 | ppm per % vol | 10000.0 | ppm per % vol | unit conversion | PHYSICAL_CONSTANT | not checked yet: code literal with no primary source (T-AUD-22); the code cites: HC ppm → % volume (1 % = 10 000 ppm); NOx ppm → %. wiki: delta-relations/08 — validity vsum is computed in % volume. |
| CK0045 | labs/comlab/comlab/analytics/power_loss_analytics.py:62 | narrowband O2 stoich window low | 0.4 | V | narrowband zirconia sensor | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: wiki: OBD_VOCABULARY §12.1 — stoich window low |
| CK0046 | labs/comlab/comlab/analytics/power_loss_analytics.py:63 | narrowband O2 stoich window high | 0.5 | V | narrowband zirconia sensor | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: wiki: OBD_VOCABULARY §12.1 — stoich window high |
| CK0151 | labs/comlab/comlab/schemas/ingestion.py:88 | VIN length | 17 | characters | ISO 3779 VIN | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: lld: §3.2 |
| CK0173 | labs/comlab/comlab/schemas/ingestion.py:215 | O2 sensor voltage range | 0.0 – 1.5 | V | freeze-frame narrowband O2 voltage | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22) |
| CK0180 | labs/comlab/comlab/schemas/ingestion.py:343 | control-module voltage range | 0.0 – 18.0 | V | OBDLiveDataPayload input validation | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: wiki: 02_lab_input_contract.md §2a |
| CK0183 | labs/comlab/comlab/schemas/ingestion.py:352 | MAF range | 0.0 – 655.35 | g/s | SAE J1979 PID $10 range | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki; consumer: SF-004 |
| CK0185 | labs/comlab/comlab/schemas/ingestion.py:355 | coolant temperature range | -40.0 – 140.0 | °C | OBDLiveDataPayload input validation | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki; consumer: SF-006 |
| CK0188 | labs/comlab/comlab/schemas/ingestion.py:358 | ECU perceived lambda range | 0.7 – 1.3 | - | normalized_obd_lambda input validation | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22); the code cites: lld: §3.2 — None when OBD channel absent (legacy/Euro 1-2 no-OBD sessions) |
| CK1589 | labs/comlab/comlab/config/proposals/taxonomy_backbone.yaml:27 | ECU sensor reference supply voltage | 5 | V | P06XX PCM 5V sensor reference | ANALYSER_SPEC | not checked yet: code literal with no primary source (T-AUD-22) |
