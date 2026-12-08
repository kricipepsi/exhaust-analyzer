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

## Topic: fault rules of the GASLab ontology (`gas_lab_ontology.yaml`), part 4 of 5

Row: T-GASA-33 (2026-12-08). Answer goes to C:/4DApp/external_research/answers/T-GASA-33_<date>.<tool>.md.
These claims are diagnostic trip thresholds of a petrol five-gas and OBD-II tool (model years 1990-2010).
Emissions research papers do not state these workshop-level thresholds.
Workshop manuals, OBD documents, and analyser makers' guides are the sources wanted.

1. What tailpipe CO2 concentration (% vol) does a petrol workshop or analyser source state for worn valve seals at idle (W1606), worn piston rings at idle (W1613), a POA signature at idle baseline (W1624), EGR stuck closed at idle baseline (W1648), EGR stuck open at idle baseline (W1654), and a saturated EVAP canister at idle baseline (W1666)?
2. What tailpipe NOx concentration (ppm) does a petrol workshop or analyser source state at idle baseline for worn valve seals (W1608), worn piston rings (W1615), and EGR stuck open (W1656)?
3. What lambda value or range does a petrol workshop or analyser source state for worn valve seals at idle (W1609), worn piston rings at idle baseline (W1616) and at 2500 rpm (W1621), and EGR stuck closed at idle baseline (W1651)?
4. What tailpipe HC concentration (ppm) does a petrol workshop or analyser source state for worn piston rings at idle (W1611) and at 2500 rpm (W1619), EGR stuck closed at idle baseline (W1646), EGR stuck open at idle baseline (W1652), and a saturated EVAP canister at idle (W1664)?
5. What tailpipe CO concentration (% vol) does a petrol workshop or analyser source state for worn piston rings at idle baseline (W1612) and at 2500 rpm (W1620), EGR stuck closed at idle baseline (W1647), EGR stuck open at idle baseline (W1653), and a saturated EVAP canister at idle (W1665)?
6. What tailpipe O2 concentration (% vol) does a petrol workshop or analyser source state for EGR stuck closed at idle baseline (W1649)?

Sources to try first: Bosch Automotive Handbook, OEM workshop manuals of 1990-2010 petrol cars, MOTOR or MOTOR Age five-gas diagnostic articles, the ASE L1 study guide, analyser makers' application notes (Bosch, Snap-on, AVL, Sensors Inc.), and EPA or CARB I/M manuals.

## Claims

| claim_id | source file:line | quantity | value | unit | condition | class | why suspect |
|---|---|---|---|---|---|---|---|
| W1606 | gaslab/data/gas_lab_ontology.yaml:383 | CO2 | 11.0 – 14.5 | % vol | WORN_VALVE_SEALS, idle | DIAGNOSTIC_THRESHOLD | the wiki gives CO2 12.5–13.5 % at idle for this fault (W0575) |
| W1608 | gaslab/data/gas_lab_ontology.yaml:385 | NOx | 0 – 100 | ppm | WORN_VALVE_SEALS, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1609 | gaslab/data/gas_lab_ontology.yaml:386 | lambda | 0.97 – 1.03 | - | WORN_VALVE_SEALS, idle | DIAGNOSTIC_THRESHOLD | the wiki gives λ 0.95–0.97 at idle for this fault (W0577) |
| W1611 | gaslab/data/gas_lab_ontology.yaml:395 | HC | 0 – 100 | ppm | WORN_PISTON_RINGS, idle | DIAGNOSTIC_THRESHOLD | the wiki gives HC 100–150 ppm at idle for this fault (W0587) |
| W1612 | gaslab/data/gas_lab_ontology.yaml:396 | CO | 0.0 – 0.5 | % vol | WORN_PISTON_RINGS, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1613 | gaslab/data/gas_lab_ontology.yaml:397 | CO2 | 14.5 – 16.0 | % vol | WORN_PISTON_RINGS, idle | DIAGNOSTIC_THRESHOLD | the wiki gives CO2 ~14 % at idle for this fault (W0588) |
| W1615 | gaslab/data/gas_lab_ontology.yaml:399 | NOx | 0 – 100 | ppm | WORN_PISTON_RINGS, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1616 | gaslab/data/gas_lab_ontology.yaml:400 | lambda | 0.97 – 1.03 | - | WORN_PISTON_RINGS, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1619 | gaslab/data/gas_lab_ontology.yaml:410 | HC | 250 – 20000 | ppm | WORN_PISTON_RINGS, 2500 rpm | DIAGNOSTIC_THRESHOLD | the wiki rings row gives HC > 300 ppm at 2500 rpm (W0592) |
| W1620 | gaslab/data/gas_lab_ontology.yaml:411 | CO | 0.8 – 15.0 | % vol | WORN_PISTON_RINGS, 2500 rpm | DIAGNOSTIC_THRESHOLD | the wiki rings row gives CO 0.5–1.0 % (W0593) and > 0.5 % (W0645) at 2500 rpm |
| W1621 | gaslab/data/gas_lab_ontology.yaml:412 | lambda | 0.97 – 1.03 | - | WORN_PISTON_RINGS, 2500 rpm | DIAGNOSTIC_THRESHOLD | the wiki rings row gives λ < 0.99 at 2500 rpm (W0596) |
| W1624 | gaslab/data/gas_lab_ontology.yaml:422 | CO2 | 0.0 – 14.5 | % vol | POA_SIGNATURE, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1646 | gaslab/data/gas_lab_ontology.yaml:472 | HC | 0 – 100 | ppm | EGR_STUCK_CLOSED, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1647 | gaslab/data/gas_lab_ontology.yaml:473 | CO | 0.1 – 0.5 | % vol | EGR_STUCK_CLOSED, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1648 | gaslab/data/gas_lab_ontology.yaml:474 | CO2 | 14.5 – 16.0 | % vol | EGR_STUCK_CLOSED, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1649 | gaslab/data/gas_lab_ontology.yaml:475 | O2 | 0.0 – 0.5 | % vol | EGR_STUCK_CLOSED, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1651 | gaslab/data/gas_lab_ontology.yaml:477 | lambda | 0.97 – 1.03 | - | EGR_STUCK_CLOSED, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1652 | gaslab/data/gas_lab_ontology.yaml:491 | HC | 100 – 20000 | ppm | EGR_STUCK_OPEN, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1653 | gaslab/data/gas_lab_ontology.yaml:492 | CO | 0.5 – 15.0 | % vol | EGR_STUCK_OPEN, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1654 | gaslab/data/gas_lab_ontology.yaml:493 | CO2 | 0.0 – 14.5 | % vol | EGR_STUCK_OPEN, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1656 | gaslab/data/gas_lab_ontology.yaml:495 | NOx | 0 – 100 | ppm | EGR_STUCK_OPEN, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1664 | gaslab/data/gas_lab_ontology.yaml:522 | HC | 100 – 500 | ppm | EVAP_CANISTER_SATURATED, idle | DIAGNOSTIC_THRESHOLD | the wiki says idle reads normal for this fault and its purge-valve case reads HC 40 ppm at idle (W0756), below this 100 ppm floor |
| W1665 | gaslab/data/gas_lab_ontology.yaml:523 | CO | 0.5 – 3.0 | % vol | EVAP_CANISTER_SATURATED, idle | DIAGNOSTIC_THRESHOLD | the wiki says idle reads normal for this fault and its purge-valve case reads CO 0.12 % at idle (W0757), below this 0.5 % floor |
| W1666 | gaslab/data/gas_lab_ontology.yaml:524 | CO2 | 0.0 – 13.0 | % vol | EVAP_CANISTER_SATURATED, idle baseline | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
