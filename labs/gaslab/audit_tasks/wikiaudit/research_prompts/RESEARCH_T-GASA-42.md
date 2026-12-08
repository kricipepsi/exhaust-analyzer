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

## Topic: fault atlas part A (wiki 05), part 3 of 3

Row: T-GASA-42 (2026-12-08). Answer goes to C:/4DApp/external_research/answers/T-GASA-42_<date>.<tool>.md.
These values are diagnostic trip thresholds of a petrol five-gas and OBD-II tool for model years 1990-2010. Emissions research papers do not state these workshop-level thresholds. The sources wanted are OEM workshop manuals, OBD-II diagnostic documents, and five-gas analyser makers' guides for petrol engines.

1. What tailpipe HC concentration (ppm) does a petrol five-gas diagnostic source report for retarded ignition timing at idle (W0461) and at 2500 rpm (W0467), for a silicone-poisoned upstream oxygen sensor (W0481), and for a worn engine with blow-by or oil consumption (W0487)?
2. What tailpipe CO concentration (% vol) does a petrol five-gas source give for retarded ignition timing at idle (W0462) and for a silicone-poisoned upstream oxygen sensor (W0480)?
3. What tailpipe CO2 concentration (% vol) is reported for retarded ignition timing at idle (W0463) and at 2500 rpm (W0468), and for a worn petrol engine (W0488)?
4. What tailpipe O2 concentration (% vol) is reported for retarded ignition timing at idle (W0464) and for a worn petrol engine (W0489), and what tailpipe NOx concentration (ppm) is reported for retarded ignition timing at idle (W0465)?
5. What tailpipe chemical lambda (and OBD-reported lambda where compared) does a diagnostic source give for retarded ignition timing at idle (W0466) and at 2500 rpm (W0469), a low-biased upstream oxygen sensor (W0473), a silicone-poisoned upstream oxygen sensor (W0479, W0482), a high-biased upstream oxygen sensor (W0485), a worn petrol engine (W0490), and a catalyst failing to light off (W0548)?
6. For a silicone-poisoned narrowband zirconia upstream oxygen sensor on a 1990-2010 petrol car, what stuck sensor voltage (W0476), switch rate per 10 seconds (W0477), and fuel trim percentage (W0478) do OEM workshop manuals or OBD-II diagnostic guides state?
7. In five-gas exhaust analysis of a petrol engine, what range or threshold for the gas-sum (triangle sum) test indicates an exhaust air leak (W0544)?

Sources to try first: Bosch Automotive Handbook, OEM workshop manuals of 1990-2010 petrol cars, MOTOR or MOTOR Age five-gas diagnostic articles, the ASE L1 study guide, analyser makers' application notes (Bosch, Snap-on, AVL, Sensors Inc.), SAE J1979 or J1930, and EPA or CARB I/M manuals.

## Claims

| claim_id | source file:line | quantity | value | unit | condition | class | why suspect |
|---|---|---|---|---|---|---|---|
| W0461 | wiki/05_fault_atlas_part_a.md:99 | HC | 300–800 | ppm | TIMING_RETARDED, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0462 | wiki/05_fault_atlas_part_a.md:99 | CO | 0.05–0.15 | % vol | TIMING_RETARDED, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0463 | wiki/05_fault_atlas_part_a.md:99 | CO2 | < 11 | % vol | TIMING_RETARDED, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0464 | wiki/05_fault_atlas_part_a.md:99 | O2 | 1.5–3.5 | % vol | TIMING_RETARDED, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0465 | wiki/05_fault_atlas_part_a.md:99 | NOx | 0–5 | ppm | TIMING_RETARDED, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0466 | wiki/05_fault_atlas_part_a.md:99 | lambda (false lean) | 1.05–1.15 | - | TIMING_RETARDED, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0467 | wiki/05_fault_atlas_part_a.md:100 | HC | 250–600 | ppm | TIMING_RETARDED, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0468 | wiki/05_fault_atlas_part_a.md:100 | CO2 | 9–11.5 | % vol | TIMING_RETARDED, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0469 | wiki/05_fault_atlas_part_a.md:100 | lambda | 1.04–1.12 | - | TIMING_RETARDED, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0473 | wiki/05_fault_atlas_part_a.md:105 | lambda (chem) | < 1.0 | - | O2_SENSOR_BIASED_LOW | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0476 | wiki/05_fault_atlas_part_a.md:107 | silicone-poisoned sensor stuck voltage | ~0.10–0.15 | V | narrowband zirconia, Si poisoning | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0477 | wiki/05_fault_atlas_part_a.md:107 | silicone-poisoned sensor switch rate | < 4 / 10 s | switches | narrowband zirconia, Si poisoning | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0478 | wiki/05_fault_atlas_part_a.md:107 | fuel trims pegged | > +15 | % | Si-poisoned upstream sensor | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0479 | wiki/05_fault_atlas_part_a.md:107 | lambda (chem) | ≈ 0.86 | - | Si-poisoned upstream sensor | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0480 | wiki/05_fault_atlas_part_a.md:107 | CO | 4–5 | % vol | Si-poisoned upstream sensor | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0481 | wiki/05_fault_atlas_part_a.md:107 | HC | ~400 | ppm | Si-poisoned upstream sensor | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0482 | wiki/05_fault_atlas_part_a.md:107 | lambda gas vs OBD example | 0.86 vs 1.07 | - | Si-poisoned upstream sensor | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0485 | wiki/05_fault_atlas_part_a.md:111 | lambda (chem) | > 1.0 | - | O2_SENSOR_BIASED_HIGH | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0487 | wiki/05_fault_atlas_part_a.md:116 | HC | 150–300 | ppm | WORN_ENGINE | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0488 | wiki/05_fault_atlas_part_a.md:116 | CO2 | 11–14.4 | % vol | WORN_ENGINE | DIAGNOSTIC_THRESHOLD | RESOLVED T-AUD-157 (sourcing S04) (was 11–13) |
| W0489 | wiki/05_fault_atlas_part_a.md:116 | O2 | 1–2 | % vol | WORN_ENGINE | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0490 | wiki/05_fault_atlas_part_a.md:116 | lambda | ≈ 1.0–1.03 | - | WORN_ENGINE | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0544 | wiki/05_fault_atlas_part_a.md:164 | triangle sum for air leak | outside [14,18] | % vol | EXHAUST_AIR_LEAK | DIAGNOSTIC_THRESHOLD | contradicts the leak discriminator < 14 or > 16 % (W0437); outside [14,18] is also the SAMPLE_INVALID definition (W0449), so the gate would halt before EXHAUST_AIR_LEAK |
| W0548 | wiki/05_fault_atlas_part_a.md:166 | lambda | ≈ 1.0 | - | CATALYST_NOT_LIGHTING_OFF | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
