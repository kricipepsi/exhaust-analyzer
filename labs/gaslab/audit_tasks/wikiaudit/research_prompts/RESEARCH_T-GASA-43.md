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

## Topic: fault atlas, oil and mechanical faults (wiki 06a), part 1 of 4

Row: T-GASA-43 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-GASA-43_<date>.<tool>.md.

These claims are diagnostic trip thresholds of a petrol five-gas and OBD-II tool (model years 1990-2010) covering oil-consumption and mechanical faults. Emissions research papers do not state these fault-specific trip values. Workshop manuals, OBD documents, and analyser makers' guides for petrol vehicles are the sources wanted.

1. What tailpipe HC concentration (in ppm) do petrol-engine workshop manuals, OBD guides, or five-gas analyser application notes report for GDI intake valve carbon deposits at idle (W0561), and for worn valve stem seals at idle (W0573) and at 2500 rpm (W0579)?
2. What tailpipe CO concentration (in % vol) do petrol-engine workshop or five-gas analyser sources state for a ruptured vacuum fuel-pressure regulator diaphragm (W0565), a GDI high-pressure fuel pump internal seal leak (W0569), and worn valve stem seals at idle (W0574, W0584) and at 2500 rpm (W0580)?
3. What tailpipe CO2 concentration (in % vol) do petrol-engine five-gas analyser guides or workshop manuals report for worn valve stem seals at idle (W0575) and at 2500 rpm (W0581)?
4. What tailpipe O2 concentration (in % vol) do petrol-engine five-gas analyser guides or workshop manuals state for worn valve stem seals at idle (W0576)?
5. What lambda value or range do petrol-engine workshop manuals, OBD documents, or five-gas analyser guides give for a flat camshaft (W0560), GDI intake valve carbon deposits at idle and 2500 rpm (W0562), a ruptured vacuum fuel-pressure regulator diaphragm (W0566), a GDI high-pressure fuel pump internal seal leak (W0570), and worn valve stem seals at idle (W0577, W0585) and at 2500 rpm (W0582)?
6. What OBD-II fuel trim values (STFT and LTFT in %) do petrol-engine workshop manuals or OBD diagnostic guides report for a ruptured vacuum fuel-pressure regulator diaphragm (W0567, W0568), and for worn valve stem seals at idle (W0578) and at 2500 rpm (W0583)?

Sources to try first: Bosch Automotive Handbook; OEM workshop manuals of 1990-2010 petrol cars (port-injected and GDI); MOTOR and MOTOR Age five-gas diagnostic articles; ASE L1 Advanced Engine Performance study guide; analyser makers' application notes (Bosch, Snap-on, AVL, Sensors Inc.); SAE J1979.

## Claims

| claim_id | source file:line | quantity | value | unit | condition | class | why suspect |
|---|---|---|---|---|---|---|---|
| W0560 | wiki/06a_fault_atlas_oil_mechanical.md:39 | lambda | ≈ 1.0 | - | FLAT_CAMSHAFT | DIAGNOSTIC_THRESHOLD | the relation and summary for the same fault give HC 150–300 ppm, O2 1.5–3.0 % and a false-lean λ (W0664, W0678), not a near-unchanged vector with λ ≈ 1.0 |
| W0561 | wiki/06a_fault_atlas_oil_mechanical.md:44 | HC | > 100 | ppm | GDI_INTAKE_VALVE_CARBON, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0562 | wiki/06a_fault_atlas_oil_mechanical.md:44 | lambda | > 1.0 at idle → ≈ 1.0 at 2500 rpm | - | GDI_INTAKE_VALVE_CARBON | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0565 | wiki/06a_fault_atlas_oil_mechanical.md:49 | CO | > 3.0 | % vol | VACUUM_REGULATOR_DIAPHRAGM_RUPTURE | DIAGNOSTIC_THRESHOLD | the relation and summary for the same fault give CO 2.0–5.0 % (W0668) |
| W0566 | wiki/06a_fault_atlas_oil_mechanical.md:49 | lambda | < 0.85 | - | VACUUM_REGULATOR_DIAPHRAGM_RUPTURE | DIAGNOSTIC_THRESHOLD | the relation and summary for the same fault give λ < 0.90 (W0669) |
| W0567 | wiki/06a_fault_atlas_oil_mechanical.md:50 | STFT | ≤ −20 | % | VACUUM_REGULATOR_DIAPHRAGM_RUPTURE | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0568 | wiki/06a_fault_atlas_oil_mechanical.md:50 | LTFT | ≤ −23 | % | VACUUM_REGULATOR_DIAPHRAGM_RUPTURE | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0569 | wiki/06a_fault_atlas_oil_mechanical.md:54 | CO | > 3.0 | % vol | GDI_HPFP_INTERNAL_SEAL_LEAK | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0570 | wiki/06a_fault_atlas_oil_mechanical.md:54 | lambda | < 0.85 | - | GDI_HPFP_INTERNAL_SEAL_LEAK | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0573 | wiki/06a_fault_atlas_oil_mechanical.md:64 | HC | 300–500 | ppm | WORN_VALVE_SEALS, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0574 | wiki/06a_fault_atlas_oil_mechanical.md:64 | CO | 0.8–1.2 | % vol | WORN_VALVE_SEALS, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0575 | wiki/06a_fault_atlas_oil_mechanical.md:64 | CO2 | 12.5–13.5 | % vol | WORN_VALVE_SEALS, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0576 | wiki/06a_fault_atlas_oil_mechanical.md:64 | O2 | < 0.5 | % vol | WORN_VALVE_SEALS, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0577 | wiki/06a_fault_atlas_oil_mechanical.md:64 | lambda | 0.95–0.97 | - | WORN_VALVE_SEALS, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0578 | wiki/06a_fault_atlas_oil_mechanical.md:64 | fuel trims | ± 8 | % | WORN_VALVE_SEALS, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0579 | wiki/06a_fault_atlas_oil_mechanical.md:65 | HC | ≤ 35 | ppm | WORN_VALVE_SEALS, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0580 | wiki/06a_fault_atlas_oil_mechanical.md:65 | CO | ≤ 0.15 | % vol | WORN_VALVE_SEALS, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0581 | wiki/06a_fault_atlas_oil_mechanical.md:65 | CO2 | 14.5–15.5 | % vol | WORN_VALVE_SEALS, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0582 | wiki/06a_fault_atlas_oil_mechanical.md:65 | lambda | ~ 1.0 | - | WORN_VALVE_SEALS, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0583 | wiki/06a_fault_atlas_oil_mechanical.md:65 | fuel trims | ± 8 | % | WORN_VALVE_SEALS, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0584 | wiki/06a_fault_atlas_oil_mechanical.md:68 | CO | ~0.95 | % vol | WORN_VALVE_SEALS, idle (v2 refinement) | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0585 | wiki/06a_fault_atlas_oil_mechanical.md:68 | lambda | ~0.96 | - | WORN_VALVE_SEALS, idle (v2 refinement) | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
