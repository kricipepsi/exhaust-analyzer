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

## Topic: rules of thumb in the COMLab case library (`entries.yaml`), part 1 of 2

Row: T-AUD-275 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-AUD-275_<date>.<tool>.md.
These are literal values in the code of a petrol five-gas and OBD-II diagnostic tool (model years 1990-2010): thresholds, typical ranges, constants or input bounds. The code names no primary source for them. Workshop manuals, SAE J1979/J1930 or OBD documents, and analyser makers' guides are the sources wanted.

1. What empirical rate or floor of misleading or unreliable driver symptom reports is documented in automotive diagnostic, warranty, or service-bay reliability literature for petrol-engine troubleshooting (CK1418)?
2. For petrol-engine starting issues (no-start or hard-start complaints) on 1990-2010 vehicles, what prior probability or fault-frequency bands do workshop, warranty, or diagnostic studies report for battery/starter/charging-circuit faults (CK1447, CK1448), fuel-delivery pump check-valve or leakdown faults (CK1449, CK1450), and low-compression engine mechanical faults (CK1451)?
3. For rough idle or shudder complaints on 1990-2010 petrol engines, what prior probability or fault-frequency bands do diagnostic or service-bay sources report for vacuum leaks or unmetered air (CK1452, CK1453), ignition system faults such as spark plugs or coils (CK1454, CK1455), and engine mechanical faults such as low compression or valve issues (CK1456)?
4. For lack-of-power or hesitation complaints on 1990-2010 petrol engines, what prior probability or fault-frequency bands do diagnostic or service-bay sources report for ignition coil breakdown under load (CK1457, CK1458), air-fuel metering faults such as a contaminated MAF or O2 sensor (CK1459, CK1460), and catalyst or exhaust restriction (CK1461)?

Sources to try first: Bosch Automotive Handbook, OEM workshop manuals of 1990-2010 petrol cars, ASE L1 study guide, MOTOR or MOTOR Age diagnostic articles, SAE technical papers on fault frequency and symptom-based diagnostics, and analyser makers' application notes (Bosch, Snap-on).

## Claims

| claim_id | source file:line | quantity | value | unit | condition | class | why suspect |
|---|---|---|---|---|---|---|---|
| CK1418 | labs/comlab/comlab/config/proposals/entries.yaml:230 | misleading symptom-report floor | ~35 | % | DNAresearch.md empirical symptom-report reliability | RULE_OF_THUMB | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1447 | labs/comlab/comlab/config/proposals/entries.yaml:360 | prior probability band lower bound | 50 | % | vehicle_starting_issues, Battery / Starter / Charging Circuit | RULE_OF_THUMB | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1448 | labs/comlab/comlab/config/proposals/entries.yaml:360 | prior probability band upper bound | 70 | % | vehicle_starting_issues, Battery / Starter / Charging Circuit | RULE_OF_THUMB | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1449 | labs/comlab/comlab/config/proposals/entries.yaml:363 | prior probability band lower bound | 20 | % | vehicle_starting_issues, Fuel-Delivery (Pump check-valve / leakdown) | RULE_OF_THUMB | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1450 | labs/comlab/comlab/config/proposals/entries.yaml:363 | prior probability band upper bound | 30 | % | vehicle_starting_issues, Fuel-Delivery (Pump check-valve / leakdown) | RULE_OF_THUMB | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1451 | labs/comlab/comlab/config/proposals/entries.yaml:366 | prior probability band upper bound | < 10 | % | vehicle_starting_issues, Engine Mechanical (Low Compression) | RULE_OF_THUMB | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1452 | labs/comlab/comlab/config/proposals/entries.yaml:371 | prior probability band lower bound | 50 | % | rough_idle_shudder, Vacuum Leak / Unmetered Air | RULE_OF_THUMB | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1453 | labs/comlab/comlab/config/proposals/entries.yaml:371 | prior probability band upper bound | 70 | % | rough_idle_shudder, Vacuum Leak / Unmetered Air | RULE_OF_THUMB | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1454 | labs/comlab/comlab/config/proposals/entries.yaml:374 | prior probability band lower bound | 20 | % | rough_idle_shudder, Ignition System (Spark Plugs / Coils) | RULE_OF_THUMB | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1455 | labs/comlab/comlab/config/proposals/entries.yaml:374 | prior probability band upper bound | 30 | % | rough_idle_shudder, Ignition System (Spark Plugs / Coils) | RULE_OF_THUMB | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1456 | labs/comlab/comlab/config/proposals/entries.yaml:377 | prior probability band upper bound | < 10 | % | rough_idle_shudder, Engine Mechanical (Low Compression / Valves) | RULE_OF_THUMB | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1457 | labs/comlab/comlab/config/proposals/entries.yaml:382 | prior probability band lower bound | 50 | % | lack_of_power_hesitation, Ignition System (Coil breakdown under load) | RULE_OF_THUMB | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1458 | labs/comlab/comlab/config/proposals/entries.yaml:382 | prior probability band upper bound | 70 | % | lack_of_power_hesitation, Ignition System (Coil breakdown under load) | RULE_OF_THUMB | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1459 | labs/comlab/comlab/config/proposals/entries.yaml:385 | prior probability band lower bound | 20 | % | lack_of_power_hesitation, Air-Fuel Metering (Contaminated MAF / O2) | RULE_OF_THUMB | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1460 | labs/comlab/comlab/config/proposals/entries.yaml:385 | prior probability band upper bound | 30 | % | lack_of_power_hesitation, Air-Fuel Metering (Contaminated MAF / O2) | RULE_OF_THUMB | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1461 | labs/comlab/comlab/config/proposals/entries.yaml:388 | prior probability band upper bound | < 10 | % | lack_of_power_hesitation, Catalyst / Exhaust Restriction | RULE_OF_THUMB | not checked yet: code literal with no primary source (T-AUD-22) |
