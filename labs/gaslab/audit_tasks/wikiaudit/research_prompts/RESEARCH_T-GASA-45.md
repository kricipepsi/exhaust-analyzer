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

## Topic: fault atlas, oil and mechanical faults (wiki 06a), part 3 of 4

Row: T-GASA-45 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-GASA-45_<date>.<tool>.md.

These claims are diagnostic trip thresholds and field-case readings for a petrol five-gas and OBD-II diagnostic tool (model years 1990-2010). Emissions research papers do not state these workshop-level thresholds; OEM workshop manuals, OBD-II documents, and exhaust-gas analyser makers' guides are the sources wanted.

1. What tailpipe HC concentration (ppm) do workshop, OBD, or analyser sources report for a petrol engine with degraded valve-stem seals at 2500 rpm (W0613), a stuck-open PCV valve at idle (W0615) and 2500 rpm (W0618), a head-gasket oil breach at idle (W0621) and 2500 rpm (W0626), or worn turbocharger turbine seals at idle (W0630) and 2500 rpm (W0633)?
2. What tailpipe CO concentration (% vol) do workshop, OBD, or analyser sources report for a petrol engine with a stuck-open PCV valve at idle (W0616) and 2500 rpm (W0619), a head-gasket oil breach at idle (W0622), or worn turbocharger turbine seals at idle (W0631)?
3. What tailpipe lambda value (including any false-lean reading) do workshop, OBD, or analyser sources report for a petrol engine with degraded valve-stem seals at idle (W0612) and 2500 rpm (W0614), a stuck-open PCV valve at idle (W0617) and 2500 rpm (W0620), a head-gasket oil breach at idle (W0625) and 2500 rpm (W0629), or worn turbocharger turbine seals at idle (W0632)?
4. What tailpipe O2 concentration (% vol) do workshop, OBD, or analyser sources report for a petrol engine with a head-gasket oil breach at idle (W0623) and at 2500 rpm (W0627)?
5. What tailpipe NOx concentration (ppm) do workshop, OBD, or analyser sources report for a petrol engine with a head-gasket oil breach at idle (W0624) and at 2500 rpm (W0628)?

Sources to try first: Bosch Automotive Handbook, OEM workshop manuals of 1990-2010 petrol cars, MOTOR or MOTOR Age five-gas diagnostic articles, the ASE L1 study guide, and exhaust-gas analyser application notes (Bosch, Snap-on, AVL, Sensors Inc.).

## Claims

| claim_id | source file:line | quantity | value | unit | condition | class | why suspect |
|---|---|---|---|---|---|---|---|
| W0612 | wiki/06a_fault_atlas_oil_mechanical.md:105 | lambda | 0.96 | - | field case degraded valve-stem seals, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0613 | wiki/06a_fault_atlas_oil_mechanical.md:105 | HC | 65 | ppm | field case degraded valve-stem seals, 2500 rpm | DIAGNOSTIC_THRESHOLD | the WORN_VALVE_SEALS table and router require HC ≤ 35 ppm at 2500 rpm (W0579, W0640); this field case would not route there |
| W0614 | wiki/06a_fault_atlas_oil_mechanical.md:105 | lambda | 1.00 | - | field case degraded valve-stem seals, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0615 | wiki/06a_fault_atlas_oil_mechanical.md:106 | HC | 610 | ppm | field case stuck-open PCV, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0616 | wiki/06a_fault_atlas_oil_mechanical.md:106 | CO | 1.90 | % vol | field case stuck-open PCV, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0617 | wiki/06a_fault_atlas_oil_mechanical.md:106 | lambda | 0.925 | - | field case stuck-open PCV, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0618 | wiki/06a_fault_atlas_oil_mechanical.md:106 | HC | 170 | ppm | field case stuck-open PCV, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0619 | wiki/06a_fault_atlas_oil_mechanical.md:106 | CO | 0.45 | % vol | field case stuck-open PCV, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0620 | wiki/06a_fault_atlas_oil_mechanical.md:106 | lambda | 0.988 | - | field case stuck-open PCV, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0621 | wiki/06a_fault_atlas_oil_mechanical.md:107 | HC | 340 | ppm | field case head-gasket oil breach, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0622 | wiki/06a_fault_atlas_oil_mechanical.md:107 | CO | 0.65 | % vol | field case head-gasket oil breach, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0623 | wiki/06a_fault_atlas_oil_mechanical.md:107 | O2 | 2.6 | % vol | field case head-gasket oil breach, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0624 | wiki/06a_fault_atlas_oil_mechanical.md:107 | NOx | 18 | ppm | field case head-gasket oil breach, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0625 | wiki/06a_fault_atlas_oil_mechanical.md:107 | lambda (false lean) | 1.085 | - | field case head-gasket oil breach, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0626 | wiki/06a_fault_atlas_oil_mechanical.md:107 | HC | 440 | ppm | field case head-gasket oil breach, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0627 | wiki/06a_fault_atlas_oil_mechanical.md:107 | O2 | 2.1 | % vol | field case head-gasket oil breach, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0628 | wiki/06a_fault_atlas_oil_mechanical.md:107 | NOx | 38 | ppm | field case head-gasket oil breach, 2500 rpm | DIAGNOSTIC_THRESHOLD | the COOLANT_LEAK_INTERNAL router row requires NOx to stay < 30 ppm at 2500 rpm (W0658) |
| W0629 | wiki/06a_fault_atlas_oil_mechanical.md:107 | lambda | 1.055 | - | field case head-gasket oil breach, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0630 | wiki/06a_fault_atlas_oil_mechanical.md:108 | HC | 720 | ppm | field case worn turbo turbine seals, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0631 | wiki/06a_fault_atlas_oil_mechanical.md:108 | CO | 0.07 | % vol | field case worn turbo turbine seals, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0632 | wiki/06a_fault_atlas_oil_mechanical.md:108 | lambda | 1.000 | - | field case worn turbo turbine seals, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0633 | wiki/06a_fault_atlas_oil_mechanical.md:108 | HC | 130 | ppm | field case worn turbo turbine seals, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
