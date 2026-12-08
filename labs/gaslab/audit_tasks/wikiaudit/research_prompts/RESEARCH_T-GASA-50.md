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

## Topic: catalyst and post-catalyst logic (wiki 07), part 1 of 2

Row: T-GASA-50 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-GASA-50_<date>.<tool>.md.
These values are diagnostic trip thresholds of a petrol five-gas and OBD-II tool for model years 1990-2010. Emissions research papers do not state these workshop-level thresholds. The sources wanted are OEM workshop manuals, OBD-II diagnostic documents, and five-gas analyser makers' guides for petrol engines.

1. What pre-catalyst and post-catalyst combustion efficiency percentages do petrol five-gas diagnostic sources state for a healthy engine with a failed catalyst (W0858), for a rich mixture with a healthy catalyst (W0862, W0863), and for a misfire with a healthy catalyst (W0865, W0866)?
2. What tailpipe CO concentration (% vol) do petrol five-gas or OBD-II diagnostic guides state for a healthy engine with a failed catalyst (W0859), a rich mixture with a healthy catalyst (W0864), catalyst breakthrough with P0420 set (W0873), and a pristine-exhaust P0420 case at idle and 2500 rpm (W0874)?
3. What tailpipe HC concentration (ppm) do petrol five-gas or OBD-II diagnostic sources give for a healthy engine with a failed catalyst (W0860), catalyst breakthrough with P0420 set (W0872), and a pristine-exhaust P0420 case at idle and 2500 rpm (W0875)?
4. What tailpipe O2 concentration (% vol) do petrol five-gas diagnostic guides report for a healthy engine with a failed catalyst (W0861)?
5. What tailpipe CO2 concentration (% vol) do petrol five-gas diagnostic sources state for a pristine-exhaust P0420 case at idle and 2500 rpm (W0876), and for a weak catalyst at 2500 rpm hot (W0887)?
6. What tailpipe lambda value do petrol five-gas diagnostic guides give for a pristine-exhaust P0420 case at idle and 2500 rpm (W0877)?
7. For a degraded catalyst triggering the OBD-II P0420/P0430 monitor on a 1990-2010 petrol car, what downstream-to-upstream O2 sensor cross-count ratio threshold or behavior do OEM workshop manuals or OBD-II diagnostic documents state (W0871)?

Sources to try first: Bosch Automotive Handbook, OEM workshop manuals of 1990-2010 petrol cars, MOTOR or MOTOR Age five-gas diagnostic articles, the ASE L1 study guide, analyser makers' application notes (Bosch, Snap-on, AVL, Sensors Inc.), SAE J1979 or J1930, and EPA or CARB I/M manuals.

## Claims

| claim_id | source file:line | quantity | value | unit | condition | class | why suspect |
|---|---|---|---|---|---|---|---|
| W0858 | wiki/07_catalyst_postcat_logic.md:48 | combustion efficiency post-cat | < 97 | % | healthy engine + failed cat | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0859 | wiki/07_catalyst_postcat_logic.md:48 | CO tailpipe | 0.5 – 0.9 | % vol | healthy engine + failed cat | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0860 | wiki/07_catalyst_postcat_logic.md:48 | HC tailpipe | 75 – 125 | ppm | healthy engine + failed cat | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0861 | wiki/07_catalyst_postcat_logic.md:48 | O2 tailpipe | 0.3 – 0.7 | % vol | healthy engine + failed cat | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0862 | wiki/07_catalyst_postcat_logic.md:49 | combustion efficiency pre-cat | < 90 | % | rich mixture + healthy cat | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0863 | wiki/07_catalyst_postcat_logic.md:49 | combustion efficiency post-cat | ~ 90 | % | rich mixture + healthy cat | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0864 | wiki/07_catalyst_postcat_logic.md:49 | CO tailpipe | > 1 | % vol | rich mixture + healthy cat | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0865 | wiki/07_catalyst_postcat_logic.md:50 | combustion efficiency pre-cat | < 80 | % | misfire + healthy cat | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0866 | wiki/07_catalyst_postcat_logic.md:50 | combustion efficiency post-cat | < 85 | % | misfire + healthy cat | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0871 | wiki/07_catalyst_postcat_logic.md:56 | downstream to upstream O2 cross-count ratio | approaching 1:1 | ratio | degraded cat, OBD-II P0420/P0430 monitor | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0872 | wiki/07_catalyst_postcat_logic.md:58 | HC breakthrough (failed cat) | > 80 | ppm | tailpipe, P0420 set | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0873 | wiki/07_catalyst_postcat_logic.md:58 | CO breakthrough (failed cat) | > 0.2 | % vol | tailpipe, P0420 set | DIAGNOSTIC_THRESHOLD | overlaps the healthy-cat tailpipe CO range 0.1–0.45 % in the same file (W0854) |
| W0874 | wiki/07_catalyst_postcat_logic.md:58 | CO pristine tailpipe | < 0.05 | % vol | P0420 set, idle and 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0875 | wiki/07_catalyst_postcat_logic.md:58 | HC pristine tailpipe | < 25 | ppm | P0420 set, idle and 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0876 | wiki/07_catalyst_postcat_logic.md:58 | CO2 pristine tailpipe | > 14.5 | % vol | P0420 set, idle and 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0877 | wiki/07_catalyst_postcat_logic.md:58 | lambda pristine tailpipe | 0.98–1.02 | - | P0420 set, idle and 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0887 | wiki/07_catalyst_postcat_logic.md:80 | CO2 | 14.5–16 | % vol | weak catalyst, 2500 rpm hot | DIAGNOSTIC_THRESHOLD | 16 % is above the ~15.5 % CO2 ceiling of wiki 03 (W0194) |
