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

## Topic: combustion foundations and the five-gas reference (wiki 00-03), part 2 of 3

Row: T-GASA-36 (2026-12-08). Answer goes to C:/4DApp/external_research/answers/T-GASA-36_<date>.<tool>.md.
These claims are diagnostic trip thresholds for a petrol five-gas and OBD-II diagnostic tool (model years 1990-2010). Emissions research papers generally do not state these workshop-level thresholds, so workshop manuals, OBD documents, and exhaust-gas analyser makers' guides are the sources wanted.

1. What tailpipe carbon monoxide (CO, % vol) bands do petrol workshop manuals or five-gas analyser guides give at warm idle to distinguish stoichiometric/clean-up operation, mild rich or normal pre-cat mixture, clear rich operation, and very rich operation (W0188, W0189, W0190, W0191)?
2. For a warm petrol engine at idle, what tailpipe CO (% vol) ceiling indicates a working catalytic converter, what band indicates a catalyst not lighting off, and what CO threshold under closed-loop idle indicates a failing catalyst (W0186, W0192, W0193)?
3. What tailpipe carbon dioxide (CO2, % vol) bands do petrol five-gas diagnostic guides give at warm idle for a catalyst not lighting off, a mild combustion deficit, and severe combustion failure, and below what general CO2 level must a low reading be explained (W0198, W0200, W0201, W0203)?
4. What tailpipe oxygen (O2, % vol) bands do petrol five-gas diagnostic guides give at warm idle to distinguish rich or stoichiometric operation, pre-cat typical or mild lean operation, clearly lean or misfire, and severe lean / big misfire / air leak (W0210, W0211, W0212, W0213)?
5. At warm idle on a petrol engine, what tailpipe O2 (% vol) band is cited for a catalytic converter operating at the edge of light-off (W0208)?
6. Under a complete non-combustion condition (negligible HC and CO with ambient-level CO2), what tailpipe O2 (% vol) reading do petrol five-gas analyser guides state as the no-combustion signature (W0214)?

Sources to try first: Bosch Automotive Handbook, OEM workshop manuals of 1990-2010 petrol cars, MOTOR or MOTOR Age five-gas diagnostic articles, ASE L1 study guide, analyser makers' application notes (Bosch, Snap-on, AVL, Sensors Inc.), and EPA or CARB I/M manuals.

## Claims

| claim_id | source file:line | quantity | value | unit | condition | class | why suspect |
|---|---|---|---|---|---|---|---|
| W0186 | wiki/03_five_gases_reference.md:61 | CO tailpipe band | 0.5 – 0.9 | % vol | idle, warm, cat not lighting off | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0188 | wiki/03_five_gases_reference.md:64 | CO band stoich / clean-up | ≤ 0.5 | % vol | idle, warm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0189 | wiki/03_five_gases_reference.md:64 | CO band mild rich or pre-cat normal | 0.5–1.5 | % vol | idle, warm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0190 | wiki/03_five_gases_reference.md:64 | CO band clear rich | 1.5–3 | % vol | idle, warm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0191 | wiki/03_five_gases_reference.md:64 | CO band very rich | > 3 | % vol | idle, warm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0192 | wiki/03_five_gases_reference.md:66 | CO post-cat ceiling | < 0.3 | % vol | idle, warm, working cat | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0193 | wiki/03_five_gases_reference.md:66 | CO catalyst failing threshold | > 0.8 | % vol | idle, closed loop reported | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0198 | wiki/03_five_gases_reference.md:79 | CO2 tailpipe band | 13.5 – 14.5 | % vol | idle, warm, cat not lighting off | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0200 | wiki/03_five_gases_reference.md:81 | CO2 band mild combustion deficit | 11 – 13 | % vol | idle, warm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0201 | wiki/03_five_gases_reference.md:82 | CO2 band severe combustion failure | < 11 | % vol | idle, warm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0203 | wiki/03_five_gases_reference.md:84 | CO2 that must be explained | < 13 | % vol | any | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0208 | wiki/03_five_gases_reference.md:97 | O2 tailpipe band | 0.3 – 0.7 | % vol | idle, warm, cat at edge of light-off | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0210 | wiki/03_five_gases_reference.md:100 | O2 band rich or stoich | < 0.5 | % vol | idle, warm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0211 | wiki/03_five_gases_reference.md:100 | O2 band pre-cat typical or mild lean | 0.5–1.5 | % vol | idle, warm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0212 | wiki/03_five_gases_reference.md:100 | O2 band clearly lean or misfire | 1.5–4 | % vol | idle, warm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0213 | wiki/03_five_gases_reference.md:100 | O2 band severe lean / big misfire / air leak | > 4 | % vol | idle, warm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0214 | wiki/03_five_gases_reference.md:100 | O2 no-combustion signature | ≈ 20.9 | % vol | HC = 0, CO = 0, CO2 ≈ 0.04 % | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
