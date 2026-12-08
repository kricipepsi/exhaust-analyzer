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

## Topic: the gas vocabulary (`docs/GAS_VOCABULARY.md`) and the sources appendix (wiki 11)

Row: T-GASA-55 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-GASA-55_<date>.<tool>.md.
These claims are diagnostic trip thresholds for a petrol five-gas and OBD-II diagnostic tool covering model years 1990-2010. Emissions research papers do not state these workshop and diagnostic thresholds. Workshop manuals, OBD documents, and exhaust-gas analyser makers' guides are the sources wanted for these values.

1. What exhaust NOx concentration thresholds (in ppm) define a marginal reading, a fault threshold, and a high-NOx diagnostic band for a warm, idling petrol engine with a working three-way catalytic converter (W1092, W1093, W1320)?
2. What exhaust lambda ranges and thresholds define the stoichiometric, borderline rich, heavily rich, borderline lean, and heavily lean diagnostic bands, as well as the marginal and fault limits at warm idle with a working catalyst, on a petrol five-gas analyser (W1095, W1096, W1237, W1238, W1239, W1242, W1243)?
3. What tailpipe CO volume percentage is observed at idle in a stuck-open PCV valve field case on a petrol engine, and what maximum CO tier threshold applies to a pre-catalyst or non-catalyst (Euro 1) petrol vehicle in a diagnostic collision rule (W1115, W1304)?
4. What tailpipe CO2 volume percentage threshold at warm idle indicates total quench or severe combustion loss in a petrol engine (W1311)?
5. What percentage-by-volume bands define the normal range and any borderline low or borderline high ranges of the five-gas diagnostic triangle on a running petrol engine sample (W1252, W1253, W1326)?
6. What tailpipe HC concentration floor (in ppm) at 2500 rpm indicates worn piston rings in a petrol engine (W1341)?

Sources to try first: Bosch Automotive Handbook; OEM workshop manuals for 1990-2010 petrol cars; MOTOR and MOTOR Age five-gas diagnostic articles; ASE L1 study guide; analyser makers' application notes (Bosch, Snap-on, AVL, Sensors Inc.); EPA and CARB I/M manuals.

## Claims

| claim_id | source file:line | quantity | value | unit | condition | class | why suspect |
|---|---|---|---|---|---|---|---|
| W1092 | wiki/11_sources_appendices.md:59 | NOx marginal | 100 – 500 | ppm | idle reference, warm, working cat | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1093 | wiki/11_sources_appendices.md:59 | NOx fault | > 500 | ppm | idle reference, warm, working cat | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1095 | wiki/11_sources_appendices.md:60 | lambda marginal | 0.97 – 1.03 | - | idle reference, warm, working cat | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1096 | wiki/11_sources_appendices.md:60 | lambda fault | < 0.97 or > 1.03 | - | idle reference, warm, working cat | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1115 | wiki/11_sources_appendices.md:86 | CO | ~1.9 | % vol | field case stuck-open PCV, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1237 | docs/GAS_VOCABULARY.md:186 | lambda band HEAVILY_RICH | < 0.92 | - | LambdaBand classification | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1238 | docs/GAS_VOCABULARY.md:187 | lambda band BORDERLINE_RICH | 0.92 – 0.97 | - | LambdaBand classification | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1239 | docs/GAS_VOCABULARY.md:188 | lambda band STOICHIOMETRIC | 0.97 – 1.03 | - | LambdaBand classification | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1242 | docs/GAS_VOCABULARY.md:191 | lambda band BORDERLINE_LEAN | 1.03 – 1.07 | - | LambdaBand classification | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1243 | docs/GAS_VOCABULARY.md:192 | lambda band HEAVILY_LEAN | > 1.07 | - | LambdaBand classification | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1252 | docs/GAS_VOCABULARY.md:218 | triangle BORDERLINE low band | 14 – 15 | % vol | running-engine sample | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1253 | docs/GAS_VOCABULARY.md:218 | triangle BORDERLINE high band | 15.5 – 16 | % vol | running-engine sample | DIAGNOSTIC_THRESHOLD | contradicts §10.6 of the same file, where 15.0–16.0 is the normal band (W1326) and no upper borderline band exists |
| W1304 | docs/GAS_VOCABULARY.md:375 | collision rule CO tier max (no cat) | 1.5 | % vol | RULE_COLLISION, has_catalyst false (Euro 1 no-cat) | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1311 | docs/GAS_VOCABULARY.md:386 | CO2 band total quench | ≤ 5.0 | % vol | idle, warm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1320 | docs/GAS_VOCABULARY.md:406 | NOx band high | 500 – 1500 | ppm | idle, warm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1326 | docs/GAS_VOCABULARY.md:418 | triangle normal band | 15.0 – 16.0 | % vol | running-engine sample | DIAGNOSTIC_THRESHOLD | contradicts the BORDERLINE band 15.5–16 in §5 of the same file (W1253) |
| W1341 | docs/GAS_VOCABULARY.md:452 | HC (vocabulary band floor) | ≥ 250 | ppm | WORN_PISTON_RINGS, 2500 rpm | DIAGNOSTIC_THRESHOLD | the wiki rings row and the code test give HC > 300 ppm at 2500 rpm (W0592), not 250 |
