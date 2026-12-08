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

## Topic: fault atlas part A (wiki 05), part 1 of 3

Row: T-GASA-40 (2026-12-08). Answer goes to C:/4DApp/external_research/answers/T-GASA-40_<date>.<tool>.md.
These claims are diagnostic trip thresholds of a petrol five-gas and OBD-II tool (model years 1990-2010).
Emissions research papers do not state these workshop-level thresholds, so workshop manuals, OBD documents,
and analyser makers' guides are the sources wanted.

1. What tailpipe CO concentration (% vol) thresholds do workshop, OBD, or five-gas analyser sources give to diagnose a rich mixture (W0408), a lean mixture (W0413), a lean misfire (W0425), and a rich misfire (W0430) on 1990-2010 petrol cars?
2. What tailpipe CO2 concentration (% vol) thresholds do those sources give for diagnosing a rich mixture (W0409), a lean mixture (W0414), an ignition misfire (W0418), and a lean misfire (W0426) on 1990-2010 petrol cars?
3. What tailpipe O2 concentration (% vol) thresholds do those sources give for diagnosing a rich mixture (W0410), a lean mixture (W0415), an ignition misfire (W0419), a lean misfire (W0427), and a rich misfire (W0431) on 1990-2010 petrol cars?
4. What tailpipe HC concentration (ppm) thresholds or ranges do those sources give for diagnosing a lean mixture (W0412), an ignition misfire (W0417), and a lean misfire (W0424) on 1990-2010 petrol cars?
5. What tailpipe NOx concentration (ppm) thresholds do those sources give for an ignition misfire (W0420), and for a lean misfire pattern that points to EGR failure or oil burning (W0429) on 1990-2010 petrol cars?
6. What calculated exhaust lambda thresholds do five-gas analyser guides and workshop sources give for diagnosing a rich mixture (W0411), a lean mixture (W0416), a false-lean reading during ignition misfire (W0421), a lean misfire (W0428), and a rich misfire (W0432) on 1990-2010 petrol cars?
7. What diagnostic sum or "triangle" value of CO and O2 (% vol) do five-gas analyser manuals give when both CO and O2 are elevated during a rich misfire (W0434) on 1990-2010 petrol cars?

Sources to try first: Bosch Automotive Handbook, Snap-on / Sun and Bosch five-gas analyser application notes, MOTOR / MOTOR Age five-gas diagnostic articles, ASE L1 Advanced Engine Performance study guides, and OEM workshop manuals for 1990-2010 petrol cars.

## Claims

| claim_id | source file:line | quantity | value | unit | condition | class | why suspect |
|---|---|---|---|---|---|---|---|
| W0408 | wiki/05_fault_atlas_part_a.md:44 | CO | > 1.5 | % vol | RICH_MIXTURE | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0409 | wiki/05_fault_atlas_part_a.md:44 | CO2 | < 13 | % vol | RICH_MIXTURE | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0410 | wiki/05_fault_atlas_part_a.md:44 | O2 | < 0.5 | % vol | RICH_MIXTURE | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0411 | wiki/05_fault_atlas_part_a.md:44 | lambda | < 0.97 | - | RICH_MIXTURE | DIAGNOSTIC_THRESHOLD | RESOLVED wiki edit (was < 0.95) |
| W0412 | wiki/05_fault_atlas_part_a.md:49 | HC | < 300 | ppm | LEAN_MIXTURE | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0413 | wiki/05_fault_atlas_part_a.md:49 | CO | < 0.1 | % vol | LEAN_MIXTURE | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0414 | wiki/05_fault_atlas_part_a.md:49 | CO2 | < 13 | % vol | LEAN_MIXTURE | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0415 | wiki/05_fault_atlas_part_a.md:49 | O2 | > 2.5 | % vol | LEAN_MIXTURE | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0416 | wiki/05_fault_atlas_part_a.md:49 | lambda | > 1.05 | - | LEAN_MIXTURE | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0417 | wiki/05_fault_atlas_part_a.md:54 | HC | > 1000 | ppm | IGNITION_MISFIRE | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0418 | wiki/05_fault_atlas_part_a.md:54 | CO2 | < 10 | % vol | IGNITION_MISFIRE | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0419 | wiki/05_fault_atlas_part_a.md:54 | O2 | > 3.0 | % vol | IGNITION_MISFIRE | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0420 | wiki/05_fault_atlas_part_a.md:54 | NOx | < 50 | ppm | IGNITION_MISFIRE | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0421 | wiki/05_fault_atlas_part_a.md:54 | lambda (false-lean) | ≥ 1.0 | - | IGNITION_MISFIRE | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0424 | wiki/05_fault_atlas_part_a.md:59 | HC | 200–600 | ppm | LEAN_MISFIRE | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0425 | wiki/05_fault_atlas_part_a.md:59 | CO | < 0.2 | % vol | LEAN_MISFIRE | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0426 | wiki/05_fault_atlas_part_a.md:59 | CO2 | < 12 | % vol | LEAN_MISFIRE | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0427 | wiki/05_fault_atlas_part_a.md:59 | O2 | > 4 | % vol | LEAN_MISFIRE | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0428 | wiki/05_fault_atlas_part_a.md:59 | lambda | > 1.15 | - | LEAN_MISFIRE | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0429 | wiki/05_fault_atlas_part_a.md:60 | NOx pointing to EGR failure or oil burning | > 500 | ppm | LEAN_MISFIRE pattern | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0430 | wiki/05_fault_atlas_part_a.md:64 | CO | > 1.0 | % vol | RICH_MISFIRE | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0431 | wiki/05_fault_atlas_part_a.md:64 | O2 | > 2.0 | % vol | RICH_MISFIRE | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0432 | wiki/05_fault_atlas_part_a.md:64 | lambda | < 1.0 | - | RICH_MISFIRE | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0434 | wiki/05_fault_atlas_part_a.md:65 | triangle sum for rich misfire | ≈ 15.5 | % vol | CO and O2 both high (COLLISION) | DIAGNOSTIC_THRESHOLD | wiki 04 and the summary in the same file give ≈ 15 % (W0297, W0542) |
