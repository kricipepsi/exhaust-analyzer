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

## Topic: fault atlas, oil and mechanical faults (wiki 06a), part 4 of 4

Row: T-GASA-46 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-GASA-46_<date>.<tool>.md.
These claims are diagnostic trip thresholds of a petrol five-gas and OBD-II tool (model years 1990-2010) for oil-burning and mechanical engine faults. Emissions research papers do not state these workshop thresholds, so workshop manuals, OBD documents and analyser makers' guides are the sources wanted.

1. What exhaust lambda values or directions do petrol workshop or analyser sources report for worn turbocharger turbine seals at 2500 rpm (W0634), worn valve seals from idle to 2500 rpm (W0642), worn piston rings at 2500 rpm (W0647), a generally worn engine (W0650), a POA turbo-seal oil-burning sub-mode (W0654), and a ruptured vacuum fuel-pressure regulator diaphragm (W0669)?
2. What tailpipe HC concentrations (in ppm) do petrol diagnostic sources give at idle for a worn engine (W0648), a POA turbo-seal sub-mode (W0651), and an internal coolant leak (W0656), as well as for a flat camshaft (W0664) and GDI intake-valve carbon deposits (W0666)?
3. What tailpipe CO percentages (% vol) do petrol workshop or analyser guides state for worn piston rings at 2500 rpm (W0645), a POA turbo-seal sub-mode (W0652, W0662), and a ruptured vacuum fuel-pressure regulator diaphragm (W0668)?
4. What tailpipe O2 percentages (% vol) do petrol five-gas diagnostic sources report for an internal coolant leak at idle (W0657), a flat camshaft (W0665), and GDI intake-valve carbon deposits (W0667)?
5. What OBD-II fuel trim percentages (%) do petrol diagnostic sources report at 2500 rpm for a worn engine (W0649) and a POA turbo-seal sub-mode (W0653)?
6. What tailpipe NOx concentration (in ppm) do petrol five-gas diagnostic guides state for an internal coolant leak at idle and 2500 rpm (W0658)?

Sources to try first: Bosch Automotive Handbook; OEM workshop manuals for 1990-2010 petrol cars; MOTOR and MOTOR Age five-gas diagnostic articles; ASE L1 study guides; analyser makers' application notes (Bosch, Snap-on, AVL, Sensors Inc.); and EPA or CARB I/M diagnostic manuals.

## Claims

| claim_id | source file:line | quantity | value | unit | condition | class | why suspect |
|---|---|---|---|---|---|---|---|
| W0634 | wiki/06a_fault_atlas_oil_mechanical.md:108 | lambda | 1.002 | - | field case worn turbo turbine seals, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0642 | wiki/06a_fault_atlas_oil_mechanical.md:118 | lambda | 0.96→1.0 | - | WORN_VALVE_SEALS, idle to 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0645 | wiki/06a_fault_atlas_oil_mechanical.md:119 | CO | > 0.5 | % vol | WORN_PISTON_RINGS, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0647 | wiki/06a_fault_atlas_oil_mechanical.md:119 | lambda | →< 0.99 | - | WORN_PISTON_RINGS, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0648 | wiki/06a_fault_atlas_oil_mechanical.md:120 | HC | 150–300 | ppm | WORN_ENGINE, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0649 | wiki/06a_fault_atlas_oil_mechanical.md:120 | fuel trims | ~ 0 | % | WORN_ENGINE, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0650 | wiki/06a_fault_atlas_oil_mechanical.md:120 | lambda | 1.0–1.03 | - | WORN_ENGINE | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0651 | wiki/06a_fault_atlas_oil_mechanical.md:121 | HC | > 500 | ppm | POA turbo-seal sub-mode, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0652 | wiki/06a_fault_atlas_oil_mechanical.md:121 | CO | ≈ 0 | % vol | POA turbo-seal sub-mode | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0653 | wiki/06a_fault_atlas_oil_mechanical.md:121 | fuel trims | ~ 0 | % | POA turbo-seal sub-mode, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0654 | wiki/06a_fault_atlas_oil_mechanical.md:121 | lambda | 1.0 | - | POA turbo-seal sub-mode | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0656 | wiki/06a_fault_atlas_oil_mechanical.md:123 | HC | 200–400 | ppm | COOLANT_LEAK_INTERNAL, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0657 | wiki/06a_fault_atlas_oil_mechanical.md:123 | O2 | > 2 | % vol | COOLANT_LEAK_INTERNAL, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0658 | wiki/06a_fault_atlas_oil_mechanical.md:123 | NOx | < 30 | ppm | COOLANT_LEAK_INTERNAL, idle and 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0662 | wiki/06a_fault_atlas_oil_mechanical.md:125 | CO | ~0 | % vol | POA turbo-seal sub-mode | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0664 | wiki/06a_fault_atlas_oil_mechanical.md:131 | HC | 150–300 | ppm | FLAT_CAMSHAFT | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0665 | wiki/06a_fault_atlas_oil_mechanical.md:131 | O2 | 1.5–3.0 | % vol | FLAT_CAMSHAFT | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0666 | wiki/06a_fault_atlas_oil_mechanical.md:133 | HC | 250–600 | ppm | GDI_INTAKE_VALVE_CARBON | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0667 | wiki/06a_fault_atlas_oil_mechanical.md:133 | O2 | 0.8–2.0 | % vol | GDI_INTAKE_VALVE_CARBON | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0668 | wiki/06a_fault_atlas_oil_mechanical.md:136 | CO | 2.0–5.0 | % vol | VACUUM_REGULATOR_DIAPHRAGM_RUPTURE | DIAGNOSTIC_THRESHOLD | the gas vector for the same fault gives CO > 3.0 % (W0565) |
| W0669 | wiki/06a_fault_atlas_oil_mechanical.md:136 | lambda | < 0.90 | - | VACUUM_REGULATOR_DIAPHRAGM_RUPTURE | DIAGNOSTIC_THRESHOLD | the gas vector for the same fault gives λ < 0.85 (W0566) |
