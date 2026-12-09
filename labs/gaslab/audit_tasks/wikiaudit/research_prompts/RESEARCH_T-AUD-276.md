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

## Topic: rules of thumb in the COMLab case library (`entries.yaml`), part 2 of 2

Row: T-AUD-276 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-AUD-276_<date>.<tool>.md.
These are literal values in the code of a petrol five-gas and OBD-II diagnostic tool (model years 1990-2010): thresholds, typical ranges, constants or input bounds. The code names no primary source for them. Workshop manuals, SAE J1979/J1930 or OBD documents, and analyser makers' guides are the sources wanted.

1. For a 1990-2010 petrol car presenting with poor fuel economy, fuel odor, or abnormal sound (`poor_economy_fuel_odor_sound`), what prior probability or fault-frequency share (in %) do published diagnostic or workshop sources give for emission control sensors such as oxygen sensor or coolant temperature sensor (CTS) bias (`CK1462`, `CK1463`), fuel-delivery faults such as rich trim or injector leaks (`CK1464`, `CK1465`), and EVAP purge or fuel cap seal faults (`CK1466`)?
2. For a 1990-2010 petrol car presenting with engine dying or stalling (`engine_dies_or_stalls`), what prior probability or fault-frequency share (in %) do published diagnostic or workshop sources give for idle control faults such as IACV or throttle carbon (`CK1467`, `CK1468`), position sensors or electrical contacts (`CK1469`, `CK1470`), and primary fuel-delivery faults such as the fuel pump motor (`CK1471`)?
3. For a 1990-2010 petrol car presenting with visible exhaust smoke (`visible_exhaust_smoke`), what prior probability or fault-frequency share (in %) do published diagnostic or workshop sources give for engine mechanical faults such as valve seals, gaskets, or piston rings (`CK1472`, `CK1473`), fuel injection system faults such as severe rich injector drool (`CK1474`, `CK1475`), and external fluid seepage such as oil gasket leaks (`CK1476`)?

Sources to try first: Bosch Automotive Handbook, OEM workshop manuals and TSBs for 1990-2010 petrol cars, the ASE A8/L1 study guides, MOTOR or MOTOR Age diagnostic articles, and analyser makers' application notes (Bosch, Snap-on, AVL).

## Claims

| claim_id | source file:line | quantity | value | unit | condition | class | why suspect |
|---|---|---|---|---|---|---|---|
| CK1462 | labs/comlab/comlab/config/proposals/entries.yaml:393 | prior probability band lower bound | 50 | % | poor_economy_fuel_odor_sound, Emission Control Sensors (Oxygen / CTS bias) | RULE_OF_THUMB | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1463 | labs/comlab/comlab/config/proposals/entries.yaml:393 | prior probability band upper bound | 70 | % | poor_economy_fuel_odor_sound, Emission Control Sensors (Oxygen / CTS bias) | RULE_OF_THUMB | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1464 | labs/comlab/comlab/config/proposals/entries.yaml:396 | prior probability band lower bound | 20 | % | poor_economy_fuel_odor_sound, Fuel-Delivery (Rich trim / Injector leak) | RULE_OF_THUMB | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1465 | labs/comlab/comlab/config/proposals/entries.yaml:396 | prior probability band upper bound | 30 | % | poor_economy_fuel_odor_sound, Fuel-Delivery (Rich trim / Injector leak) | RULE_OF_THUMB | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1466 | labs/comlab/comlab/config/proposals/entries.yaml:399 | prior probability band upper bound | < 10 | % | poor_economy_fuel_odor_sound, EVAP Purge / Fuel Cap Seal | RULE_OF_THUMB | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1467 | labs/comlab/comlab/config/proposals/entries.yaml:404 | prior probability band lower bound | 50 | % | engine_dies_or_stalls, Idle Control (IACV / Throttle carbon) | RULE_OF_THUMB | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1468 | labs/comlab/comlab/config/proposals/entries.yaml:404 | prior probability band upper bound | 70 | % | engine_dies_or_stalls, Idle Control (IACV / Throttle carbon) | RULE_OF_THUMB | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1469 | labs/comlab/comlab/config/proposals/entries.yaml:407 | prior probability band lower bound | 20 | % | engine_dies_or_stalls, Position Sensors / Electrical Contacts | RULE_OF_THUMB | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1470 | labs/comlab/comlab/config/proposals/entries.yaml:407 | prior probability band upper bound | 30 | % | engine_dies_or_stalls, Position Sensors / Electrical Contacts | RULE_OF_THUMB | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1471 | labs/comlab/comlab/config/proposals/entries.yaml:410 | prior probability band upper bound | < 10 | % | engine_dies_or_stalls, Primary Fuel-Delivery (Fuel pump motor) | RULE_OF_THUMB | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1472 | labs/comlab/comlab/config/proposals/entries.yaml:415 | prior probability band lower bound | 50 | % | visible_exhaust_smoke, Engine Mechanical (Valve seals / gaskets / rings) | RULE_OF_THUMB | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1473 | labs/comlab/comlab/config/proposals/entries.yaml:415 | prior probability band upper bound | 70 | % | visible_exhaust_smoke, Engine Mechanical (Valve seals / gaskets / rings) | RULE_OF_THUMB | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1474 | labs/comlab/comlab/config/proposals/entries.yaml:418 | prior probability band lower bound | 20 | % | visible_exhaust_smoke, Fuel Injection System (Severe rich drool) | RULE_OF_THUMB | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1475 | labs/comlab/comlab/config/proposals/entries.yaml:418 | prior probability band upper bound | 30 | % | visible_exhaust_smoke, Fuel Injection System (Severe rich drool) | RULE_OF_THUMB | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1476 | labs/comlab/comlab/config/proposals/entries.yaml:421 | prior probability band upper bound | < 10 | % | visible_exhaust_smoke, External Fluid Seepage (Oil gasket leak) | RULE_OF_THUMB | not checked yet: code literal with no primary source (T-AUD-22) |
