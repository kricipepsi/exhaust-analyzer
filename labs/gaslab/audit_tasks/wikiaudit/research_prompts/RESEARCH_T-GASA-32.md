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

## Topic: fault rules of the GASLab ontology (`gas_lab_ontology.yaml`), part 3 of 5

Row: T-GASA-32 (2026-12-08). Answer goes to C:/4DApp/external_research/answers/T-GASA-32_<date>.<tool>.md.
These claims are diagnostic trip thresholds for a petrol five-gas and OBD-II diagnostic tool covering model years 1990-2010. Emissions research papers generally do not state these fault-specific workshop thresholds, so workshop manuals, OBD documents, and exhaust-gas analyser makers' diagnostic guides are the sources wanted. All queries and sources apply strictly to petrol (spark-ignition) engines.

1. For petrol engines at idle, what tailpipe CO concentration (% vol) does a workshop manual or five-gas diagnostic guide report for a worn engine (W1570), a flat camshaft (W1576), GDI intake valve carbon buildup (W1583), and worn valve seals (W1605)?
2. For petrol engines, what tailpipe CO2 concentration (% vol) does a workshop manual or five-gas diagnostic guide report for a worn engine (W1571), and at idle baseline for a flat camshaft (W1577), GDI intake valve carbon buildup (W1584), a ruptured vacuum fuel-pressure regulator diaphragm (W1591), and a GDI high-pressure fuel pump internal seal leak (W1598)?
3. For petrol engines, what tailpipe O2 concentration (% vol) does a workshop manual or five-gas diagnostic guide report for a worn engine (W1572), a flat camshaft (W1578), GDI intake valve carbon buildup (W1585), and at idle baseline for a ruptured vacuum regulator diaphragm (W1592) and a GDI HPFP internal seal leak (W1599)?
4. For petrol engines at idle baseline, what tailpipe NOx concentration (ppm) does a workshop manual or five-gas diagnostic guide report for a worn engine (W1573), a flat camshaft (W1579), a ruptured vacuum regulator diaphragm (W1593), and a GDI HPFP internal seal leak (W1600)?
5. For petrol engines, what tailpipe HC concentration (ppm) does a workshop manual or five-gas diagnostic guide report for a flat camshaft (W1575), and at idle baseline for a ruptured vacuum regulator diaphragm (W1589) and a GDI HPFP internal seal leak (W1596)?
6. For petrol engines, what exhaust lambda value does a workshop manual or five-gas diagnostic guide report for a worn engine (W1574), and at idle for a flat camshaft (W1580) and GDI intake valve carbon buildup (W1587)?

Sources to try first: Bosch Automotive Handbook, OEM workshop manuals for 1990-2010 petrol cars, MOTOR or MOTOR Age five-gas diagnostic articles, the ASE L1 Advanced Engine Performance study guide, and analyser makers' application notes (Bosch, Snap-on, AVL, Sensors Inc.).

## Claims

| claim_id | source file:line | quantity | value | unit | condition | class | why suspect |
|---|---|---|---|---|---|---|---|
| W1570 | gaslab/data/gas_lab_ontology.yaml:293 | CO | 0.1 – 1.0 | % vol | WORN_ENGINE, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1571 | gaslab/data/gas_lab_ontology.yaml:294 | CO2 | 11.0 – 14.4 | % vol | WORN_ENGINE | DIAGNOSTIC_THRESHOLD | the wiki gives CO2 11–13 % for this fault (W0488); RESOLVED T-AUD-157 (was 13.0 – 16.0) |
| W1572 | gaslab/data/gas_lab_ontology.yaml:295 | O2 | 0.0 – 0.3 | % vol | WORN_ENGINE | DIAGNOSTIC_THRESHOLD | the wiki gives O2 1–2 % for this fault (W0489) |
| W1573 | gaslab/data/gas_lab_ontology.yaml:296 | NOx | 0 – 100 | ppm | WORN_ENGINE, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1574 | gaslab/data/gas_lab_ontology.yaml:297 | lambda | 0.97 – 1.03 | - | WORN_ENGINE | DIAGNOSTIC_THRESHOLD | the wiki gives λ ≈ 1.0–1.03 for this fault (W0490) |
| W1575 | gaslab/data/gas_lab_ontology.yaml:304 | HC | 0 – 100 | ppm | FLAT_CAMSHAFT | DIAGNOSTIC_THRESHOLD | the wiki gives HC 150–300 ppm for this fault (W0664) |
| W1576 | gaslab/data/gas_lab_ontology.yaml:305 | CO | 0.0 – 0.5 | % vol | FLAT_CAMSHAFT, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1577 | gaslab/data/gas_lab_ontology.yaml:306 | CO2 | 13.0 – 16.0 | % vol | FLAT_CAMSHAFT, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1578 | gaslab/data/gas_lab_ontology.yaml:307 | O2 | 0.0 – 0.5 | % vol | FLAT_CAMSHAFT | DIAGNOSTIC_THRESHOLD | the wiki gives O2 1.5–3.0 % for this fault (W0665) |
| W1579 | gaslab/data/gas_lab_ontology.yaml:308 | NOx | 0 – 100 | ppm | FLAT_CAMSHAFT, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1580 | gaslab/data/gas_lab_ontology.yaml:309 | lambda | 0.97 – 1.03 | - | FLAT_CAMSHAFT, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1583 | gaslab/data/gas_lab_ontology.yaml:326 | CO | 0.0 – 1.5 | % vol | GDI_INTAKE_VALVE_CARBON, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1584 | gaslab/data/gas_lab_ontology.yaml:327 | CO2 | 11.0 – 16.0 | % vol | GDI_INTAKE_VALVE_CARBON, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1585 | gaslab/data/gas_lab_ontology.yaml:328 | O2 | 2.0 – 22.0 | % vol | GDI_INTAKE_VALVE_CARBON | DIAGNOSTIC_THRESHOLD | the wiki relation for this fault gives O2 0.8–2.0 % (W0667); this 2.0 % floor excludes it |
| W1587 | gaslab/data/gas_lab_ontology.yaml:330 | lambda | 1.0 – 2.5 | - | GDI_INTAKE_VALVE_CARBON, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1589 | gaslab/data/gas_lab_ontology.yaml:340 | HC | 300 – 20000 | ppm | VACUUM_REGULATOR_DIAPHRAGM_RUPTURE, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1591 | gaslab/data/gas_lab_ontology.yaml:342 | CO2 | 0.0 – 13.0 | % vol | VACUUM_REGULATOR_DIAPHRAGM_RUPTURE, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1592 | gaslab/data/gas_lab_ontology.yaml:343 | O2 | 0.0 – 0.3 | % vol | VACUUM_REGULATOR_DIAPHRAGM_RUPTURE, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1593 | gaslab/data/gas_lab_ontology.yaml:344 | NOx | 0 – 50 | ppm | VACUUM_REGULATOR_DIAPHRAGM_RUPTURE, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1596 | gaslab/data/gas_lab_ontology.yaml:361 | HC | 300 – 20000 | ppm | GDI_HPFP_INTERNAL_SEAL_LEAK, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1598 | gaslab/data/gas_lab_ontology.yaml:363 | CO2 | 0.0 – 13.0 | % vol | GDI_HPFP_INTERNAL_SEAL_LEAK, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1599 | gaslab/data/gas_lab_ontology.yaml:364 | O2 | 0.0 – 0.3 | % vol | GDI_HPFP_INTERNAL_SEAL_LEAK, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1600 | gaslab/data/gas_lab_ontology.yaml:365 | NOx | 0 – 50 | ppm | GDI_HPFP_INTERNAL_SEAL_LEAK, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1605 | gaslab/data/gas_lab_ontology.yaml:382 | CO | 0.0 – 0.5 | % vol | WORN_VALVE_SEALS, idle | DIAGNOSTIC_THRESHOLD | the wiki gives CO 0.8–1.2 % at idle for this fault (W0574) |
