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

## Topic: fault rules of the GASLab ontology (`gas_lab_ontology.yaml`), part 1 of 5

Row: T-GASA-30 (2026-12-08). Answer goes to C:/4DApp/external_research/answers/T-GASA-30_<date>.<tool>.md.
These claims are diagnostic trip thresholds of a petrol five-gas and OBD-II tool (model years 1990-2010). Emissions research papers do not state these workshop-level fault thresholds, so workshop manuals, OBD documents, and analyser makers' guides are the sources wanted.

1. What tailpipe hydrocarbon (HC) concentration limits or ranges (in ppm) do workshop manuals or analyser guides give for a petrol engine under an exhaust air leak collision check (W1449), advanced or retarded cam timing at 2500 rpm (W1457, W1458), an internal coolant leak (W1469), or at idle baseline during rich mixture (W1482), rich misfire (W1506), exhaust air leak (W1512), and high combustion temperature (W1518)?
2. What tailpipe carbon monoxide (CO) concentration limits or ranges (in % vol) do sources give for a petrol engine during rich mixture (W1483), or at idle baseline during ignition misfire (W1495), exhaust air leak (W1513), and high combustion temperature (W1519)?
3. What tailpipe carbon dioxide (CO2) or combustion-triangle validity upper-edge limits and fault ranges (in % vol) do sources give for a running petrol engine sample (W1438), an internal coolant leak dilution ceiling (W1468), or at idle baseline during rich misfire (W1508), exhaust air leak (W1514), and high combustion temperature (W1520)?
4. What tailpipe oxygen (O2) concentration limits or ranges (in % vol) do sources give for a petrol engine during rich mixture (W1485) and at idle baseline during high combustion temperature (W1521)?
5. What tailpipe nitrogen oxides (NOx) concentration limits or ranges (in ppm) do sources give for a petrol engine at idle baseline during rich mixture (W1486), rich misfire (W1510), and exhaust air leak (W1516)?
6. What lambda (air-fuel equivalence ratio) limits or ranges do sources give for a petrol engine during rich mixture (W1487) and at idle baseline during high combustion temperature (W1523)?

Sources to try first: Bosch Automotive Handbook, MOTOR and MOTOR Age five-gas diagnostic articles, ASE L1 study guide, OEM workshop manuals for 1990-2010 petrol cars, and analyser makers' application notes (Bosch, Snap-on, AVL, Sensors Inc.).

## Claims

| claim_id | source file:line | quantity | value | unit | condition | class | why suspect |
|---|---|---|---|---|---|---|---|
| W1438 | gaslab/data/gas_lab_ontology.yaml:23 | triangle VALID band upper edge | 16.0 | % vol | running-engine sample | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1449 | gaslab/data/gas_lab_ontology.yaml:48 | collision rule HC max for EXHAUST_AIR_LEAK | ≤ 100 | ppm | RULE_COLLISION, EXHAUST_AIR_LEAK branch | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1457 | gaslab/data/gas_lab_ontology.yaml:64 | WVT HC atlas floor | 250 | ppm | RULE_WVT, CAM_TIMING_ADVANCED, matching 2500 rpm reading | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1458 | gaslab/data/gas_lab_ontology.yaml:64 | WVT HC atlas floor | 300 | ppm | RULE_WVT, CAM_TIMING_RETARDED_MAF, matching 2500 rpm reading | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1468 | gaslab/data/gas_lab_ontology.yaml:74 | coolant rule CO2 dilution ceiling | ≤ 12.0 | % vol | COOLANT_LEAK_INTERNAL | DIAGNOSTIC_THRESHOLD | the wiki gives CO2 < 11.5 % for the same fault (W0759) |
| W1469 | gaslab/data/gas_lab_ontology.yaml:74 | coolant rule HC floor | ≥ 300 | ppm | COOLANT_LEAK_INTERNAL | DIAGNOSTIC_THRESHOLD | the wiki gives HC 200–400 ppm for the same fault (W0656); a 300 ppm floor excludes the lower part |
| W1482 | gaslab/data/gas_lab_ontology.yaml:109 | HC | 0 – 300 | ppm | RICH_MIXTURE, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1483 | gaslab/data/gas_lab_ontology.yaml:110 | CO | 0.5 – 15.0 | % vol | RICH_MIXTURE | DIAGNOSTIC_THRESHOLD | floor 0.5 % differs from the wiki RICH_MIXTURE CO > 1.5 % (W0408) |
| W1485 | gaslab/data/gas_lab_ontology.yaml:112 | O2 | 0.0 – 1.0 | % vol | RICH_MIXTURE | DIAGNOSTIC_THRESHOLD | maximum 1.0 % differs from the wiki RICH_MIXTURE O2 < 0.5 % (W0410) |
| W1486 | gaslab/data/gas_lab_ontology.yaml:113 | NOx | 0 – 100 | ppm | RICH_MIXTURE, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1487 | gaslab/data/gas_lab_ontology.yaml:114 | lambda | 0.5 – 0.97 | - | RICH_MIXTURE | DIAGNOSTIC_THRESHOLD | maximum 0.97 differs from the wiki RICH_MIXTURE λ < 0.95 (W0411) |
| W1495 | gaslab/data/gas_lab_ontology.yaml:134 | CO | 0.0 – 0.5 | % vol | IGNITION_MISFIRE, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1506 | gaslab/data/gas_lab_ontology.yaml:157 | HC | 300 – 20000 | ppm | RICH_MISFIRE, idle baseline | DIAGNOSTIC_THRESHOLD | the cited vocabulary band real_combustion_fault starts at 250 ppm (W1293), not 300; the wiki gives no HC number for this fault |
| W1508 | gaslab/data/gas_lab_ontology.yaml:159 | CO2 | 0.0 – 13.0 | % vol | RICH_MISFIRE, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1510 | gaslab/data/gas_lab_ontology.yaml:161 | NOx | 0 – 100 | ppm | RICH_MISFIRE, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1512 | gaslab/data/gas_lab_ontology.yaml:169 | HC | 0 – 100 | ppm | EXHAUST_AIR_LEAK, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1513 | gaslab/data/gas_lab_ontology.yaml:170 | CO | 0.1 – 0.5 | % vol | EXHAUST_AIR_LEAK, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1514 | gaslab/data/gas_lab_ontology.yaml:171 | CO2 | 0.0 – 13.0 | % vol | EXHAUST_AIR_LEAK, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1516 | gaslab/data/gas_lab_ontology.yaml:173 | NOx | 0 – 100 | ppm | EXHAUST_AIR_LEAK, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1518 | gaslab/data/gas_lab_ontology.yaml:181 | HC | 0 – 100 | ppm | HIGH_COMBUSTION_TEMP, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1519 | gaslab/data/gas_lab_ontology.yaml:182 | CO | 0.1 – 0.5 | % vol | HIGH_COMBUSTION_TEMP, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1520 | gaslab/data/gas_lab_ontology.yaml:183 | CO2 | 13.0 – 16.0 | % vol | HIGH_COMBUSTION_TEMP, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1521 | gaslab/data/gas_lab_ontology.yaml:184 | O2 | 0.0 – 0.5 | % vol | HIGH_COMBUSTION_TEMP, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1523 | gaslab/data/gas_lab_ontology.yaml:186 | lambda | 0.97 – 1.03 | - | HIGH_COMBUSTION_TEMP, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
