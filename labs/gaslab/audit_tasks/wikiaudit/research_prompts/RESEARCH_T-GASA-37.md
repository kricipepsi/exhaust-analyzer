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

## Topic: combustion foundations and the five-gas reference (wiki 00-03), part 3 of 3

Row: T-GASA-37 (2026-12-08). Answer goes to C:/4DApp/external_research/answers/T-GASA-37_<date>.<tool>.md.

These claims are diagnostic trip thresholds of a petrol five-gas and OBD-II tool (model years 1990-2010). Emissions research papers do not state these workshop thresholds, so workshop manuals, OBD documents, and analyser makers' guides are the sources wanted.

1. What tailpipe NOx concentration (in ppm) do petrol workshop manuals or five-gas analyser guides give as an elevated band at warm idle (W0224), and what NOx threshold indicates an EGR, cooling, or ignition-timing fault under load (W0227)?
2. What tailpipe HC concentration (in ppm) do five-gas diagnostic guides or workshop manuals give as the misfire pattern threshold (W0230) and as a general combustion-failure indicator (W0262) in petrol engines?
3. What tailpipe CO percentage (% vol) do petrol five-gas diagnostic charts state as the threshold for a rich-mixture pattern (W0232) and for a lean-mixture pattern (W0233)?
4. What tailpipe CO2 percentage (% vol) do petrol five-gas diagnostic charts state as the threshold for a rich-mixture pattern (W0235), a lean-mixture pattern (W0236), and a misfire pattern (W0237)?
5. What tailpipe O2 percentage (% vol) do petrol five-gas diagnostic guides give as the threshold for a rich pattern (W0239), a lean pattern or lean indicator (W0240, W0260), and a misfire pattern or misfire indicator with high HC (W0241, W0261)?
6. What tailpipe lambda value do petrol five-gas diagnostic guides give for a rich pattern (W0244) and a lean pattern (W0245), and how do analyser makers' manuals describe calculated lambda during an ignition misfire — specifically whether it reads lean or stays stoichiometric (W0246)?

Sources to try first: Bosch Automotive Handbook; MOTOR and MOTOR Age five-gas diagnostic articles; ASE L1 study guide; analyser makers' application notes (Bosch, Snap-on, AVL, Sensors Inc.); OEM workshop manuals of 1990-2010 petrol cars; EPA and CARB I/M manuals.

## Claims

| claim_id | source file:line | quantity | value | unit | condition | class | why suspect |
|---|---|---|---|---|---|---|---|
| W0224 | wiki/03_five_gases_reference.md:123 | NOx band elevated | 100 – 500 | ppm | idle, warm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0227 | wiki/03_five_gases_reference.md:126 | NOx fault band | > 1500 | ppm | under load, EGR / cooling / timing fault | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0230 | wiki/03_five_gases_reference.md:137 | HC misfire pattern | > 1000 | ppm | cheat sheet, misfire | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0232 | wiki/03_five_gases_reference.md:138 | CO rich pattern | > 1.0 | % vol | cheat sheet, rich | DIAGNOSTIC_THRESHOLD | contradicts the rich indicator CO > ~1.5 % in the same file (W0182, W0259) |
| W0233 | wiki/03_five_gases_reference.md:138 | CO lean pattern | < 0.1 | % vol | cheat sheet, lean | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0235 | wiki/03_five_gases_reference.md:139 | CO2 rich pattern | < 12 | % vol | cheat sheet, rich | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0236 | wiki/03_five_gases_reference.md:139 | CO2 lean pattern | < 12 | % vol | cheat sheet, lean | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0237 | wiki/03_five_gases_reference.md:139 | CO2 misfire pattern | < 10 | % vol | cheat sheet, misfire | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0239 | wiki/03_five_gases_reference.md:140 | O2 rich pattern | < 0.2 | % vol | cheat sheet, rich | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0240 | wiki/03_five_gases_reference.md:140 | O2 lean pattern | > 1.0 | % vol | cheat sheet, lean | DIAGNOSTIC_THRESHOLD | contradicts the lean indicator O2 > 2.5 % in the same file (W0260) |
| W0241 | wiki/03_five_gases_reference.md:140 | O2 misfire pattern | > 4.0 | % vol | cheat sheet, misfire | DIAGNOSTIC_THRESHOLD | contradicts the misfire indicator O2 > 3.0 % with high HC (W0261) |
| W0244 | wiki/03_five_gases_reference.md:142 | lambda rich pattern | < 1.000 | - | cheat sheet, rich | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0245 | wiki/03_five_gases_reference.md:142 | lambda lean pattern | > 1.000 | - | cheat sheet, lean | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0246 | wiki/03_five_gases_reference.md:142 | lambda misfire pattern (false-lean) | > 1.000 | - | cheat sheet, misfire | DIAGNOSTIC_THRESHOLD | contradicts wiki 02: λ is misfire-immune and stays ≈ 1.000 under misfire (W0094) |
| W0260 | wiki/03_five_gases_reference.md:164 | O2 lean indicator | > 2.5 | % vol | any | DIAGNOSTIC_THRESHOLD | contradicts the cheat-sheet lean pattern O2 > 1.0 % (W0240) |
| W0261 | wiki/03_five_gases_reference.md:164 | O2 misfire indicator | > 3.0 | % vol | high HC | DIAGNOSTIC_THRESHOLD | contradicts the cheat-sheet misfire pattern O2 > 4.0 % (W0241) |
| W0262 | wiki/03_five_gases_reference.md:165 | HC combustion failure indicator | > 1000 | ppm | any | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
