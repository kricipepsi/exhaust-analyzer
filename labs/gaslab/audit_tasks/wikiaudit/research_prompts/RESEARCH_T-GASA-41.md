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

## Topic: fault atlas part A (wiki 05), part 2 of 3

Row: T-GASA-41 (2026-12-08). Answer goes to C:/4DApp/external_research/answers/T-GASA-41_<date>.<tool>.md.
These values are diagnostic trip thresholds for a petrol five-gas exhaust analyser and OBD-II tool covering model years 1990-2010. Emissions research papers do not state these workshop fault thresholds, so workshop manuals, OBD-II diagnostic documents, and five-gas analyser makers' guides are the sources wanted.

1. What tailpipe O2 (% vol) threshold or range does a petrol workshop, OBD, or analyser source give to diagnose an exhaust air leak (W0435), a catalyst not lighting off (W0443), and over-advanced ignition timing at idle (W0453)?
2. What tailpipe or apparent lambda threshold or range does a petrol workshop, OBD, or analyser source give for an exhaust air leak (W0436), high combustion temperature (W0439), a catalyst not lighting off (W0444), over-advanced ignition timing at idle (W0455), and over-advanced ignition timing at 2500 rpm including closed-loop lambda control behaviour (W0457, W0460)?
3. What five-gas sum (CO + CO2 + O2, % vol) bounds does a petrol analyser or workshop source give to flag an invalid sample (W0449) versus an exhaust air leak (W0437)?
4. What tailpipe NOx (ppm) threshold or range does a petrol workshop, OBD, or analyser source give for high combustion temperature under load (W0438), an overwhelmed three-way catalyst (W0448), over-advanced ignition timing at idle (W0454), and over-advanced ignition timing at 2500 rpm (W0456)?
5. What tailpipe HC (ppm) threshold or range does a petrol workshop, OBD, or analyser source give for a catalyst not lighting off (W0440), an overwhelmed catalyst (W0445), and over-advanced ignition timing at idle (W0450)?
6. What tailpipe CO (% vol) threshold or range does a petrol workshop, OBD, or analyser source give for a catalyst not lighting off (W0441), an overwhelmed catalyst (W0446), and over-advanced ignition timing at idle (W0451)?
7. What tailpipe CO2 (% vol) threshold or range does a petrol workshop, OBD, or analyser source give for a catalyst not lighting off (W0442), an overwhelmed catalyst (W0447), and over-advanced ignition timing at idle (W0452)?

Sources to try first: Bosch Automotive Handbook, OEM workshop manuals of 1990-2010 petrol cars, MOTOR or MOTOR Age five-gas diagnostic articles, ASE L1 Advanced Engine Performance study guide, five-gas analyser makers' application notes (Bosch, Snap-on, AVL, Sensors Inc.), and EPA or CARB I/M inspection manuals.

## Claims

| claim_id | source file:line | quantity | value | unit | condition | class | why suspect |
|---|---|---|---|---|---|---|---|
| W0435 | wiki/05_fault_atlas_part_a.md:69 | O2 | > 2 | % vol | EXHAUST_AIR_LEAK | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0436 | wiki/05_fault_atlas_part_a.md:69 | lambda (false) | > 1.05 | - | EXHAUST_AIR_LEAK | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0437 | wiki/05_fault_atlas_part_a.md:70 | triangle sum for air leak | < 14 or > 16 | % vol | EXHAUST_AIR_LEAK | DIAGNOSTIC_THRESHOLD | below 14 % the triangle gate halts as INVALID (W0283), so a sum < 14 % cannot reach EXHAUST_AIR_LEAK |
| W0438 | wiki/05_fault_atlas_part_a.md:74 | NOx | > 1000 | ppm | HIGH_COMBUSTION_TEMP, under load | DIAGNOSTIC_THRESHOLD | wiki 03 gives 500–1500 ppm as healthy under load (W0226) and > 1500 ppm as the fault band (W0227) |
| W0439 | wiki/05_fault_atlas_part_a.md:74 | lambda | ≈ 1.0 | - | HIGH_COMBUSTION_TEMP | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0440 | wiki/05_fault_atlas_part_a.md:79 | HC | 75–125 | ppm | CATALYST_NOT_LIGHTING_OFF | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0441 | wiki/05_fault_atlas_part_a.md:79 | CO | 0.5–0.9 | % vol | CATALYST_NOT_LIGHTING_OFF | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0442 | wiki/05_fault_atlas_part_a.md:79 | CO2 | 13.5–14.5 | % vol | CATALYST_NOT_LIGHTING_OFF | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0443 | wiki/05_fault_atlas_part_a.md:79 | O2 | 0.3–0.7 | % vol | CATALYST_NOT_LIGHTING_OFF | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0444 | wiki/05_fault_atlas_part_a.md:79 | lambda | 0.995–1.005 | - | CATALYST_NOT_LIGHTING_OFF | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0445 | wiki/05_fault_atlas_part_a.md:84 | HC | > 200 | ppm | CATALYST_OVERWHELMED | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0446 | wiki/05_fault_atlas_part_a.md:84 | CO | > 1.0 | % vol | CATALYST_OVERWHELMED | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0447 | wiki/05_fault_atlas_part_a.md:84 | CO2 | < 12 | % vol | CATALYST_OVERWHELMED | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0448 | wiki/05_fault_atlas_part_a.md:84 | NOx | > 500 | ppm | CATALYST_OVERWHELMED | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0449 | wiki/05_fault_atlas_part_a.md:89 | triangle sum outside | [14, 18] | % vol | SAMPLE_INVALID | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0450 | wiki/05_fault_atlas_part_a.md:93 | HC | 120–250 | ppm | TIMING_OVER_ADVANCED, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0451 | wiki/05_fault_atlas_part_a.md:93 | CO | 0.10–0.30 | % vol | TIMING_OVER_ADVANCED, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0452 | wiki/05_fault_atlas_part_a.md:93 | CO2 | 11.5–13 | % vol | TIMING_OVER_ADVANCED, idle | DIAGNOSTIC_THRESHOLD | the discriminator calls the idle clean (wiki 05 line 95), yet 11.5–13 % is the mild combustion deficit band of wiki 03 (W0200) |
| W0453 | wiki/05_fault_atlas_part_a.md:93 | O2 | 0.8–1.5 | % vol | TIMING_OVER_ADVANCED, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0454 | wiki/05_fault_atlas_part_a.md:93 | NOx | 20–60 | ppm | TIMING_OVER_ADVANCED, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0455 | wiki/05_fault_atlas_part_a.md:93 | lambda | 1.01–1.04 | - | TIMING_OVER_ADVANCED, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0456 | wiki/05_fault_atlas_part_a.md:94 | NOx | > 1200 | ppm | TIMING_OVER_ADVANCED, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0457 | wiki/05_fault_atlas_part_a.md:94 | lambda | ≈ 1.0–1.06 | - | TIMING_OVER_ADVANCED, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0460 | wiki/05_fault_atlas_part_a.md:95 | lambda held by closed loop | ≈ 1.0 | - | TIMING_OVER_ADVANCED, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
