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

## Topic: fault rules of the GASLab ontology (`gas_lab_ontology.yaml`), part 5 of 5

Row: T-GASA-34 (2026-12-08). Answer goes to C:/4DApp/external_research/answers/T-GASA-34_<date>.<tool>.md.

These 20 claims are diagnostic trip thresholds of a petrol five-gas and OBD-II tool (model years 1990-2010) covering saturated EVAP canisters, EGR-dilution misfire, incomplete oxidation, incomplete combustion, and internal coolant leaks. Emissions research papers do not state these workshop-level thresholds; OEM workshop manuals, OBD documents, and analyser makers' guides are the sources wanted.

1. What exhaust O2 (% vol) threshold or range at idle does a workshop or five-gas diagnostic source give for a saturated EVAP canister (EVAP_CANISTER_SATURATED) on a petrol engine (W1667)?
2. What exhaust lambda (-) range or threshold does a workshop, OBD, or five-gas diagnostic source give for a saturated EVAP canister at idle (W1669), EGR-dilution misfire at idle (W1675), incomplete combustion at idle (W1687), and an internal coolant leak (W1693) on a petrol engine?
3. What exhaust HC (ppm) range or threshold at idle does a workshop or five-gas diagnostic source give for EGR-dilution misfire (W1670), incomplete oxidation (W1676), incomplete combustion (W1682), and an internal coolant leak (W1688) on a petrol engine?
4. What exhaust CO (% vol) range or threshold at idle does a workshop or five-gas diagnostic source give for EGR-dilution misfire (W1671), incomplete oxidation (W1677), incomplete combustion (W1683), and an internal coolant leak (W1689) on a petrol engine?
5. What exhaust CO2 (% vol) range or threshold does a workshop or five-gas diagnostic source give for EGR-dilution misfire at idle (W1672), incomplete oxidation at idle (W1678), incomplete combustion at idle (W1684), and an internal coolant leak (W1690) on a petrol engine?
6. What exhaust NOx (ppm) range or threshold does a workshop or five-gas diagnostic source give for EGR-dilution misfire at idle (W1674), incomplete combustion at idle (W1686), and an internal coolant leak (W1692) on a petrol engine?

Sources to try first: Bosch Automotive Handbook, OEM workshop manuals of 1990-2010 petrol cars, MOTOR or MOTOR Age five-gas diagnostic articles, the ASE L1 study guide, analyser makers' application notes (Bosch, Snap-on, AVL, Sensors Inc.), SAE J1979 or J1930, and EPA or CARB I/M manuals.

## Claims

| claim_id | source file:line | quantity | value | unit | condition | class | why suspect |
|---|---|---|---|---|---|---|---|
| W1667 | gaslab/data/gas_lab_ontology.yaml:525 | O2 | 0.0 – 0.5 | % vol | EVAP_CANISTER_SATURATED, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1669 | gaslab/data/gas_lab_ontology.yaml:527 | lambda | 0.5 – 1.0 | - | EVAP_CANISTER_SATURATED, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1670 | gaslab/data/gas_lab_ontology.yaml:535 | HC | 500 – 20000 | ppm | EGR_DILUTION_MISFIRE, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1671 | gaslab/data/gas_lab_ontology.yaml:536 | CO | 1.5 – 15.0 | % vol | EGR_DILUTION_MISFIRE, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1672 | gaslab/data/gas_lab_ontology.yaml:537 | CO2 | 0.0 – 14.0 | % vol | EGR_DILUTION_MISFIRE, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1674 | gaslab/data/gas_lab_ontology.yaml:539 | NOx | 0 – 100 | ppm | EGR_DILUTION_MISFIRE, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1675 | gaslab/data/gas_lab_ontology.yaml:540 | lambda | 0.97 – 1.03 | - | EGR_DILUTION_MISFIRE, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1676 | gaslab/data/gas_lab_ontology.yaml:551 | HC | 200 – 20000 | ppm | INCOMPLETE_OXIDATION, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1677 | gaslab/data/gas_lab_ontology.yaml:552 | CO | 0.5 – 15.0 | % vol | INCOMPLETE_OXIDATION, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1678 | gaslab/data/gas_lab_ontology.yaml:553 | CO2 | 0.0 – 13.0 | % vol | INCOMPLETE_OXIDATION, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1682 | gaslab/data/gas_lab_ontology.yaml:564 | HC | 200 – 20000 | ppm | INCOMPLETE_COMBUSTION, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1683 | gaslab/data/gas_lab_ontology.yaml:565 | CO | 0.5 – 5.0 | % vol | INCOMPLETE_COMBUSTION, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1684 | gaslab/data/gas_lab_ontology.yaml:566 | CO2 | 0.0 – 13.0 | % vol | INCOMPLETE_COMBUSTION, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1686 | gaslab/data/gas_lab_ontology.yaml:568 | NOx | 0 – 100 | ppm | INCOMPLETE_COMBUSTION, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1687 | gaslab/data/gas_lab_ontology.yaml:569 | lambda | 0.97 – 1.50 | - | INCOMPLETE_COMBUSTION, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1688 | gaslab/data/gas_lab_ontology.yaml:578 | HC | 300 – 20000 | ppm | COOLANT_LEAK_INTERNAL, idle | DIAGNOSTIC_THRESHOLD | the wiki gives HC 200–400 ppm for this fault (W0656); a 300 ppm floor excludes the lower part |
| W1689 | gaslab/data/gas_lab_ontology.yaml:579 | CO | 0.0 – 0.5 | % vol | COOLANT_LEAK_INTERNAL, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1690 | gaslab/data/gas_lab_ontology.yaml:580 | CO2 | 0.0 – 12.0 | % vol | COOLANT_LEAK_INTERNAL | DIAGNOSTIC_THRESHOLD | the wiki gives CO2 < 11.5 % for this fault (W0759) |
| W1692 | gaslab/data/gas_lab_ontology.yaml:582 | NOx | 0 – 100 | ppm | COOLANT_LEAK_INTERNAL | DIAGNOSTIC_THRESHOLD | the wiki gives NOx < 30 ppm at idle and 2500 rpm for this fault (W0658) |
| W1693 | gaslab/data/gas_lab_ontology.yaml:583 | lambda | 1.0 – 2.5 | - | COOLANT_LEAK_INTERNAL | DIAGNOSTIC_THRESHOLD | the wiki gives a false-lean λ > 1.05 for this fault (W0762) |
