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

## Topic: fault atlas, oil and mechanical faults (wiki 06a), part 2 of 4

Row: T-GASA-44 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-GASA-44_<date>.<tool>.md.
These claims are diagnostic trip thresholds of a petrol five-gas and OBD-II tool (model years 1990-2010) covering oil-burning and mechanical wear faults. Emissions research papers do not state these workshop-level thresholds, so workshop manuals, OBD documents, and analyser makers' guides are the sources wanted.

1. For tailpipe HC (ppm) on a petrol engine with oil burning, what values or thresholds do workshop or analyser sources give for milder worn valve-stem seals at idle (W0586), degraded valve-stem seals at idle (W0610), worn piston rings at idle (W0587, W0604) and at 2500 rpm (W0592, W0607), severe oil burning at any rpm (W0600), and catastrophic oil burning (W0601)?
2. For tailpipe CO (% vol) on a petrol engine with oil ingestion, what values or ranges do sources report for worn piston rings at idle (W0605) and at 2500 rpm (W0593, W0608), and for degraded valve-stem seals at idle (W0611)?
3. For tailpipe CO2 (% vol) on a petrol engine with worn piston rings, what values or ranges do sources state at idle (W0588) and at 2500 rpm (W0594)?
4. For tailpipe O2 (% vol) on a petrol engine with worn piston rings, what upper bounds or typical values do sources give at idle (W0589) and at 2500 rpm (W0595)?
5. For exhaust lambda on a petrol engine with worn piston rings, what values or thresholds do sources report at idle (W0590, W0606) and at 2500 rpm (W0596, W0609)?
6. For OBD-II fuel trims (%) on a petrol engine with worn piston rings, what values or thresholds do sources give at idle (W0591) and under load at 2500 rpm (W0597)?

Sources to try first: Bosch Automotive Handbook; MOTOR and MOTOR Age five-gas diagnostic articles; ASE L1 Advanced Engine Performance study guides; OEM workshop manuals for 1990-2010 petrol cars; analyser makers' application notes (Bosch, Snap-on, AVL, Sensors Inc.); EPA and CARB I/M diagnostic manuals.

## Claims

| claim_id | source file:line | quantity | value | unit | condition | class | why suspect |
|---|---|---|---|---|---|---|---|
| W0586 | wiki/06a_fault_atlas_oil_mechanical.md:68 | HC (v1 range, superseded) | 75–250 | ppm | WORN_VALVE_SEALS, idle, milder presentation | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0587 | wiki/06a_fault_atlas_oil_mechanical.md:75 | HC | 100–150 | ppm | WORN_PISTON_RINGS, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0588 | wiki/06a_fault_atlas_oil_mechanical.md:75 | CO2 | ~14 | % vol | WORN_PISTON_RINGS, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0589 | wiki/06a_fault_atlas_oil_mechanical.md:75 | O2 | < 0.5 | % vol | WORN_PISTON_RINGS, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0590 | wiki/06a_fault_atlas_oil_mechanical.md:75 | lambda | ~ 1.0 | - | WORN_PISTON_RINGS, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0591 | wiki/06a_fault_atlas_oil_mechanical.md:75 | fuel trims | ~ 0 | % | WORN_PISTON_RINGS, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0592 | wiki/06a_fault_atlas_oil_mechanical.md:76 | HC | > 300 | ppm | WORN_PISTON_RINGS, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0593 | wiki/06a_fault_atlas_oil_mechanical.md:76 | CO | 0.5–1.0 | % vol | WORN_PISTON_RINGS, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0594 | wiki/06a_fault_atlas_oil_mechanical.md:76 | CO2 | 12.5–13.5 | % vol | WORN_PISTON_RINGS, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0595 | wiki/06a_fault_atlas_oil_mechanical.md:76 | O2 | < 0.7 | % vol | WORN_PISTON_RINGS, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0596 | wiki/06a_fault_atlas_oil_mechanical.md:76 | lambda | < 0.99 | - | WORN_PISTON_RINGS, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0597 | wiki/06a_fault_atlas_oil_mechanical.md:76 | fuel trims | ≤ −12 | % | WORN_PISTON_RINGS, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0600 | wiki/06a_fault_atlas_oil_mechanical.md:92 | HC | > 500 | ppm | POA severe oil burning, any rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0601 | wiki/06a_fault_atlas_oil_mechanical.md:93 | HC | > 2000 | ppm | POA catastrophic | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0604 | wiki/06a_fault_atlas_oil_mechanical.md:104 | HC | 120 | ppm | field case worn piston rings, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0605 | wiki/06a_fault_atlas_oil_mechanical.md:104 | CO | 0.15 | % vol | field case worn piston rings, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0606 | wiki/06a_fault_atlas_oil_mechanical.md:104 | lambda | 1.00 | - | field case worn piston rings, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0607 | wiki/06a_fault_atlas_oil_mechanical.md:104 | HC | 380 | ppm | field case worn piston rings, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0608 | wiki/06a_fault_atlas_oil_mechanical.md:104 | CO | 0.85 | % vol | field case worn piston rings, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0609 | wiki/06a_fault_atlas_oil_mechanical.md:104 | lambda | 0.985 | - | field case worn piston rings, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0610 | wiki/06a_fault_atlas_oil_mechanical.md:105 | HC | 450 | ppm | field case degraded valve-stem seals, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0611 | wiki/06a_fault_atlas_oil_mechanical.md:105 | CO | 0.95 | % vol | field case degraded valve-stem seals, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
