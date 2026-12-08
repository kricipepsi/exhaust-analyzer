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

## Topic: combustion foundations and the five-gas reference (wiki 00-03), part 1 of 3

Row: T-GASA-35 (2026-12-08). Answer goes to C:/4DApp/external_research/answers/T-GASA-35_<date>.<tool>.md.
These claims are diagnostic trip thresholds of a petrol five-gas and OBD-II tool (model years 1990-2010). Emissions research papers do not state them, so workshop manuals, OBD documents, and analyser makers' guides are the sources wanted.

1. What high-speed engine RPM do petrol five-gas diagnostic procedures and I/M dual-idle test manuals specify for a dual-idle catalyst test and an RPM-differential / RPM separation test (W0011, W0121)?
2. What minimum or lower-edge value for the five-gas sum (CO + CO2 + O2, in % vol) do petrol exhaust-gas analyser guides specify as the sample-validity gate for any warm sample, including standard pump-petrol blends (W0137, W0138)?
3. What chemical efficiency values (dimensionless ratio) do petrol five-gas diagnostic references give at warm idle for healthy combustion, for a combustion deficit, and as the anchor for severe rich / incomplete burn (W0140, W0141, W0147)?
4. What carbon monoxide (CO, in % vol) thresholds do petrol five-gas workshop guides give as a general rich indicator, as a severe rich / incomplete-burn anchor, and as an upper chemically impossible sanity limit at idle with valid CO2 (W0065, W0146, W0182)?
5. What carbon dioxide (CO2, in % vol) value is cited as a severe rich / incomplete-burn anchor, and what oxygen (O2, in % vol) level is expected during pure rich over-fuelling with high CO in a petrol engine (W0145, W0149)?
6. What hydrocarbon (HC, in ppm) thresholds at warm idle do petrol five-gas diagnostic guides define for each severity band: clean / active catalyst, minor inefficiency or pre-catalyst normal, real combustion problem, severe misfire / oil / catalyst failure, and mechanical or hard ignition fault (W0177, W0178, W0179, W0180, W0181)?

Sources to try first: Bosch Automotive Handbook, OEM workshop manuals of 1990-2010 petrol cars, MOTOR or MOTOR Age five-gas diagnostic articles, the ASE L1 study guide, analyser makers' application notes (Bosch, Snap-on, AVL, Sensors Inc.), and EPA or CARB I/M manuals.

## Claims

| claim_id | source file:line | quantity | value | unit | condition | class | why suspect |
|---|---|---|---|---|---|---|---|
| W0011 | wiki/00_index.md:31 | dual-idle catalyst test high speed | 2500 | rpm | dual-idle catalyst test | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0065 | wiki/01_role_boundaries_dna_ingestion.md:122 | CO sanity rail (chemically impossible) | > 12 | % vol | idle, valid CO2 | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0121 | wiki/02_combustion_foundations.md:132 | RPM-differential test high speed | 2500 | rpm | RPM separation matrix | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0137 | wiki/02_combustion_foundations.md:153 | triangle sum (CO+CO2+O2) lower edge | near 14 | % vol | warm sample, ethanol blend | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0138 | wiki/02_combustion_foundations.md:158 | SUM_VALID_MIN triangle gate | 14.0 | % vol | any sample | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0140 | wiki/02_combustion_foundations.md:171 | chemical efficiency healthy | >= ~0.95 | - | warm idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0141 | wiki/02_combustion_foundations.md:172 | chemical efficiency combustion deficit | < ~0.95 | - | warm idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0145 | wiki/02_combustion_foundations.md:182 | CO2 severe rich anchor | ≈ 10.0 | % vol | severe rich / incomplete burn | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0146 | wiki/02_combustion_foundations.md:182 | CO severe rich anchor | ≈ 5.0 | % vol | severe rich / incomplete burn | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0147 | wiki/02_combustion_foundations.md:182 | chemical efficiency severe rich anchor | ≈ 0.67 | - | severe rich / incomplete burn | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0149 | wiki/02_combustion_foundations.md:188 | O2 in pure rich over-fuelling | ≈ 0 | % vol | high CO | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0177 | wiki/03_five_gases_reference.md:46 | HC band clean / active cat | ≤ 50 | ppm | idle, warm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0178 | wiki/03_five_gases_reference.md:46 | HC band minor inefficiency or pre-cat normal | 50–250 | ppm | idle, warm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0179 | wiki/03_five_gases_reference.md:46 | HC band real combustion problem | 250–800 | ppm | idle, warm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0180 | wiki/03_five_gases_reference.md:46 | HC band severe misfire / oil / cat failure | 800–2000 | ppm | idle, warm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0181 | wiki/03_five_gases_reference.md:46 | HC band mechanical or hard ignition fault | > 2000 | ppm | idle, warm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0182 | wiki/03_five_gases_reference.md:52 | CO rich indicator | > ~1.5 | % vol | any | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
