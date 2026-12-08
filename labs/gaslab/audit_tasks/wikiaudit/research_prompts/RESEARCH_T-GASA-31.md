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

## Topic: fault rules of the GASLab ontology (`gas_lab_ontology.yaml`), part 2 of 5

Row: T-GASA-31 (2026-12-08). Answer goes to C:/4DApp/external_research/answers/T-GASA-31_<date>.<tool>.md.

These claims are diagnostic trip thresholds for a petrol five-gas and OBD-II diagnostic tool covering model years 1990-2010. Emissions research papers generally do not state workshop diagnostic thresholds, so workshop manuals, OBD documents, and analyser makers' guides are the sources wanted.

1. For petrol engines, what tailpipe HC concentration range (in ppm) do workshop, OBD, or analyser sources state for over-advanced ignition timing at idle (W1542), retarded ignition timing at idle (W1548), an O2 sensor biased low at idle baseline (W1555), an O2 sensor biased high at idle baseline (W1563), and a worn engine (W1569)?
2. For petrol engines, what tailpipe CO concentration range (in % vol) do sources give for over-advanced ignition timing at idle (W1543), retarded ignition timing at idle (W1549), an O2 sensor biased low at idle baseline (W1556), and an O2 sensor biased high at idle baseline (W1564)?
3. For petrol engines, what tailpipe CO2 concentration range (in % vol) do sources give for over-advanced ignition timing at idle (W1544), retarded ignition timing at idle (W1550), an O2 sensor biased low at idle baseline (W1557), and an O2 sensor biased high at idle baseline (W1565)?
4. For petrol engines, what tailpipe O2 concentration range (in % vol) do sources give for over-advanced ignition timing at idle (W1545), retarded ignition timing at idle (W1551), an O2 sensor biased low at idle baseline (W1558), and an O2 sensor biased high at idle baseline (W1566)?
5. For petrol engines, what tailpipe NOx concentration range (in ppm) do sources give for a catalyst not lighting off at idle baseline (W1528), over-advanced ignition timing at idle (W1546), retarded ignition timing at idle (W1552), an O2 sensor biased low at idle baseline (W1559), and an O2 sensor biased high at idle baseline (W1567)?
6. For petrol engines, what tailpipe lambda range do sources give for over-advanced ignition timing at idle (W1547) and retarded ignition timing at idle (W1553)?

Sources to try first: Bosch Automotive Handbook, OEM workshop manuals for 1990-2010 petrol cars, MOTOR or MOTOR Age five-gas diagnostic articles, ASE L1 study guide, analyser makers' application notes (Bosch, Snap-on, AVL, Sensors Inc.), and EPA or CARB I/M manuals.

## Claims

| claim_id | source file:line | quantity | value | unit | condition | class | why suspect |
|---|---|---|---|---|---|---|---|
| W1528 | gaslab/data/gas_lab_ontology.yaml:204 | NOx | 0 – 100 | ppm | CATALYST_NOT_LIGHTING_OFF, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1542 | gaslab/data/gas_lab_ontology.yaml:239 | HC | 0 – 100 | ppm | TIMING_OVER_ADVANCED, idle | DIAGNOSTIC_THRESHOLD | the wiki gives HC 120–250 ppm at idle for this fault (W0450) |
| W1543 | gaslab/data/gas_lab_ontology.yaml:240 | CO | 0.0 – 0.5 | % vol | TIMING_OVER_ADVANCED, idle | DIAGNOSTIC_THRESHOLD | the wiki gives CO 0.10–0.30 % at idle for this fault (W0451) |
| W1544 | gaslab/data/gas_lab_ontology.yaml:241 | CO2 | 13.0 – 16.0 | % vol | TIMING_OVER_ADVANCED, idle | DIAGNOSTIC_THRESHOLD | the wiki gives CO2 11.5–13 % at idle for this fault (W0452) |
| W1545 | gaslab/data/gas_lab_ontology.yaml:242 | O2 | 0.0 – 0.5 | % vol | TIMING_OVER_ADVANCED, idle | DIAGNOSTIC_THRESHOLD | the wiki gives O2 0.8–1.5 % at idle for this fault (W0453) |
| W1546 | gaslab/data/gas_lab_ontology.yaml:243 | NOx | 1000 – 5000 | ppm | TIMING_OVER_ADVANCED, idle | DIAGNOSTIC_THRESHOLD | the wiki gives NOx 20–60 ppm at idle (W0454) and > 1200 ppm at 2500 rpm (W0456); the vocabulary band the comment cites, high_combustion_temp, is ≥ 1500 ppm (W1322) |
| W1547 | gaslab/data/gas_lab_ontology.yaml:244 | lambda | 0.97 – 1.03 | - | TIMING_OVER_ADVANCED, idle | DIAGNOSTIC_THRESHOLD | the wiki gives λ 1.01–1.04 at idle for this fault (W0455) |
| W1548 | gaslab/data/gas_lab_ontology.yaml:251 | HC | 0 – 100 | ppm | TIMING_RETARDED, idle | DIAGNOSTIC_THRESHOLD | the wiki gives HC 300–800 ppm at idle for this fault (W0461) |
| W1549 | gaslab/data/gas_lab_ontology.yaml:252 | CO | 0.0 – 0.5 | % vol | TIMING_RETARDED, idle | DIAGNOSTIC_THRESHOLD | the wiki gives CO 0.05–0.15 % at idle for this fault (W0462) |
| W1550 | gaslab/data/gas_lab_ontology.yaml:253 | CO2 | 11.0 – 16.0 | % vol | TIMING_RETARDED, idle | DIAGNOSTIC_THRESHOLD | the wiki gives CO2 < 11 % at idle for this fault (W0463) |
| W1551 | gaslab/data/gas_lab_ontology.yaml:254 | O2 | 0.0 – 0.5 | % vol | TIMING_RETARDED, idle | DIAGNOSTIC_THRESHOLD | the wiki gives O2 1.5–3.5 % at idle for this fault (W0464) |
| W1552 | gaslab/data/gas_lab_ontology.yaml:255 | NOx | 0 – 50 | ppm | TIMING_RETARDED, idle | DIAGNOSTIC_THRESHOLD | the wiki gives NOx 0–5 ppm at idle for this fault (W0465) |
| W1553 | gaslab/data/gas_lab_ontology.yaml:256 | lambda | 0.97 – 1.03 | - | TIMING_RETARDED, idle | DIAGNOSTIC_THRESHOLD | the wiki gives a false-lean λ 1.05–1.15 at idle for this fault (W0466) |
| W1555 | gaslab/data/gas_lab_ontology.yaml:263 | HC | 0 – 100 | ppm | O2_SENSOR_BIASED_LOW, idle baseline | DIAGNOSTIC_THRESHOLD | the wiki's silicone-poisoned case for this fault reads HC ~400 ppm (W0481) |
| W1556 | gaslab/data/gas_lab_ontology.yaml:264 | CO | 0.5 – 3.0 | % vol | O2_SENSOR_BIASED_LOW, idle baseline | DIAGNOSTIC_THRESHOLD | the wiki gives CO 4–5 % for the silicone-poisoned case (W0480) and 5–8 % for O2-sensor poisoning (W0335), above this 3.0 % maximum |
| W1557 | gaslab/data/gas_lab_ontology.yaml:265 | CO2 | 13.0 – 16.0 | % vol | O2_SENSOR_BIASED_LOW, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1558 | gaslab/data/gas_lab_ontology.yaml:266 | O2 | 0.0 – 0.3 | % vol | O2_SENSOR_BIASED_LOW, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1559 | gaslab/data/gas_lab_ontology.yaml:267 | NOx | 0 – 100 | ppm | O2_SENSOR_BIASED_LOW, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1563 | gaslab/data/gas_lab_ontology.yaml:280 | HC | 0 – 100 | ppm | O2_SENSOR_BIASED_HIGH, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1564 | gaslab/data/gas_lab_ontology.yaml:281 | CO | 0.0 – 0.2 | % vol | O2_SENSOR_BIASED_HIGH, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1565 | gaslab/data/gas_lab_ontology.yaml:282 | CO2 | 13.0 – 16.0 | % vol | O2_SENSOR_BIASED_HIGH, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1566 | gaslab/data/gas_lab_ontology.yaml:283 | O2 | 0.5 – 2.0 | % vol | O2_SENSOR_BIASED_HIGH, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1567 | gaslab/data/gas_lab_ontology.yaml:284 | NOx | 0 – 500 | ppm | O2_SENSOR_BIASED_HIGH, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1569 | gaslab/data/gas_lab_ontology.yaml:292 | HC | 35 – 300 | ppm | WORN_ENGINE | DIAGNOSTIC_THRESHOLD | the wiki gives HC 150–300 ppm for this fault (W0487) |
