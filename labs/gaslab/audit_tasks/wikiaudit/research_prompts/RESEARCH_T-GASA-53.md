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

## Topic: diagnostic tactics (wiki 08), part 2 of 2

Row: T-GASA-53 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-GASA-53_<date>.<tool>.md.
These claims are diagnostic trip thresholds of a petrol five-gas and OBD-II tool (model years 1990-2010). Emissions research papers do not state these workshop fault-isolation numbers. Workshop manuals, OBD documents, and analyser makers' guides are the sources wanted.

1. What exhaust O2 concentration (% vol) does a workshop or five-gas diagnostic source give for a petrol engine at low idle under a sensor rich-bias fault (W0956), at low idle under a misfire (W0959), at low idle with a burnt valve (W0968), and when the analyser probe tip is blocked in a sealed sampling system (W0986)?
2. What lambda value does a diagnostic source give for a petrol engine under a sensor rich-bias fault at idle and 2500 rpm (W0957), and at 2500 rpm when ignition timing is advanced (W0966)?
3. What exhaust HC concentration (ppm) does a source give for a petrol engine at low idle under a misfire (W0958), with advanced ignition timing (W0962), and with a burnt valve (W0967), and what percentage drop in HC at 2500 rpm compared with idle indicates a burnt valve (W0970)?
4. What exhaust CO concentration (% vol) does a diagnostic source give for a petrol engine at low idle under a misfire (W0960) and with advanced ignition timing (W0963)?
5. What exhaust CO2 concentration (% vol) does a diagnostic source give for a petrol engine at low idle under a misfire (W0961) and with a burnt valve (W0969)?
6. What exhaust NOx concentration (ppm) does a diagnostic source give for a petrol engine at low idle when ignition timing is advanced (W0964)?

Sources to try first: Bosch Automotive Handbook, OEM workshop manuals of 1990-2010 petrol cars, MOTOR or MOTOR Age five-gas diagnostic articles, ASE L1 study guides, and analyser makers' application notes (Bosch, Snap-on, AVL, Sensors Inc.).

## Claims

| claim_id | source file:line | quantity | value | unit | condition | class | why suspect |
|---|---|---|---|---|---|---|---|
| W0956 | wiki/08_diagnostic_tactics.md:69 | O2 | < 0.2 | % vol | sensor rich-bias family, low idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0957 | wiki/08_diagnostic_tactics.md:69 | lambda | < 0.85 | - | sensor rich-bias family, idle and 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0958 | wiki/08_diagnostic_tactics.md:70 | HC | > 1000 | ppm | misfire family, low idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0959 | wiki/08_diagnostic_tactics.md:70 | O2 | > 3 | % vol | misfire family, low idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0960 | wiki/08_diagnostic_tactics.md:70 | CO | < 0.2 | % vol | misfire family, low idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0961 | wiki/08_diagnostic_tactics.md:70 | CO2 | < 10 | % vol | misfire family, low idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0962 | wiki/08_diagnostic_tactics.md:71 | HC | 120–250 | ppm | ignition timing advanced, low idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0963 | wiki/08_diagnostic_tactics.md:71 | CO | < 0.2 | % vol | ignition timing advanced, low idle | DIAGNOSTIC_THRESHOLD | wiki 05 gives 0.10–0.30 % for the same idle state (W0451) |
| W0964 | wiki/08_diagnostic_tactics.md:71 | NOx | ~ 0 | ppm | ignition timing advanced, low idle | DIAGNOSTIC_THRESHOLD | wiki 05 gives 20–60 ppm for the same idle state (W0454) |
| W0966 | wiki/08_diagnostic_tactics.md:71 | lambda | ~ 1.0 | - | ignition timing advanced, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0967 | wiki/08_diagnostic_tactics.md:72 | HC | > 500 | ppm | burnt valve, low idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0968 | wiki/08_diagnostic_tactics.md:72 | O2 | > 2 | % vol | burnt valve, low idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0969 | wiki/08_diagnostic_tactics.md:72 | CO2 | < 11 | % vol | burnt valve, low idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0970 | wiki/08_diagnostic_tactics.md:72 | HC drop at 2500 rpm | > 50 | % | burnt valve | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0986 | wiki/08_diagnostic_tactics.md:105 | O2 under probe occlusion | ≈ 0 | % vol | probe tip blocked, sealed sampling system | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
