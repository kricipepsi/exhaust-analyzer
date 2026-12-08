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

## Topic: diagnostic tactics (wiki 08), part 1 of 2

Row: T-GASA-52 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-GASA-52_<date>.<tool>.md.
These claims are diagnostic trip thresholds of a petrol five-gas and OBD-II tool (model years 1990-2010). Emissions research papers do not state these workshop and analyser thresholds, so workshop manuals, OBD documents, and analyser makers' guides are the sources wanted.

1. What minimum engine coolant temperature (ECT) threshold do workshop manuals, OBD documents, or analyser guides specify as the warm-engine precondition before interpreting petrol five-gas exhaust readings (W0933)?
2. What upper limit for the exhaust-gas triangle sum (CO + CO2 + O2) do five-gas analyser guides specify as an invalid running-engine sample indicating air dilution or an unseated probe (W0938)?
3. What exhaust O2 thresholds do five-gas diagnostic guides state for a petrol vacuum/fuel lean fault at low idle (W0943) and at 2500 rpm (W0947)?
4. What exhaust CO thresholds or ranges do five-gas diagnostic guides state for a lean fault at low idle (W0944), a failing catalytic converter at idle and 2500 rpm (W0952), and a rich-biased O2/MAF sensor at idle and 2500 rpm (W0955)?
5. What exhaust HC thresholds or ranges do five-gas diagnostic guides state for a mechanical or oil-consumption fault in a diagnostic decision tree (W0937), a lean fault at low idle (W0945) and at 2500 rpm (W0949), and a failing catalytic converter at idle and 2500 rpm (W0953)?
6. What exhaust CO2 thresholds or ranges do five-gas diagnostic guides state for a lean fault at 2500 rpm (W0948) and a failing catalytic converter at idle and 2500 rpm (W0951)?
7. What lambda thresholds or ranges do five-gas diagnostic guides state for a lean fault at low idle (W0946) and at 2500 rpm (W0950), and for a failing catalytic converter at idle and 2500 rpm (W0954)?

Sources to try first: Bosch Automotive Handbook, OEM workshop manuals of 1990-2010 petrol cars, MOTOR Age five-gas diagnostic articles, ASE L1 study guide, analyser makers' application notes (Bosch, Snap-on, AVL, Sensors Inc.), SAE J1979, and EPA or CARB I/M inspection manuals.

## Claims

| claim_id | source file:line | quantity | value | unit | condition | class | why suspect |
|---|---|---|---|---|---|---|---|
| W0933 | wiki/08_diagnostic_tactics.md:39 | warm-engine precondition ECT | > 60 | °C | before any gas interpretation | DIAGNOSTIC_THRESHOLD | 60 °C is low for a warm engine (normal operating temperature is about 80–90 °C), and wiki 09 treats ECT < 75 °C after a long drive as a cold-running fault (W1005) |
| W0937 | wiki/08_diagnostic_tactics.md:56 | HC pointing to mechanical / oil fault | > 2000 | ppm | weird-gases tree | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0938 | wiki/08_diagnostic_tactics.md:58 | triangle INVALID high | > 18 | % vol | running-engine sample | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0943 | wiki/08_diagnostic_tactics.md:67 | O2 | > 3 | % vol | lean family, low idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0944 | wiki/08_diagnostic_tactics.md:67 | CO | < 0.1 | % vol | lean family, low idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0945 | wiki/08_diagnostic_tactics.md:67 | HC | 150–400 | ppm | lean family, low idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0946 | wiki/08_diagnostic_tactics.md:67 | lambda | > 1.15 | - | lean family, low idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0947 | wiki/08_diagnostic_tactics.md:67 | O2 | < 1 | % vol | lean family, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0948 | wiki/08_diagnostic_tactics.md:67 | CO2 | 14–15 | % vol | lean family, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0949 | wiki/08_diagnostic_tactics.md:67 | HC | < 50 | ppm | lean family, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0950 | wiki/08_diagnostic_tactics.md:67 | lambda | → 1.0 | - | lean family, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0951 | wiki/08_diagnostic_tactics.md:68 | CO2 | > 12 | % vol | catalyst family, idle and 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0952 | wiki/08_diagnostic_tactics.md:68 | CO | 0.5–1.5 | % vol | catalyst family, idle and 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0953 | wiki/08_diagnostic_tactics.md:68 | HC | 100–300 | ppm | catalyst family, idle and 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0954 | wiki/08_diagnostic_tactics.md:68 | lambda | 0.995–1.005 | - | catalyst family, idle and 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0955 | wiki/08_diagnostic_tactics.md:69 | CO | > 3 | % vol | sensor rich-bias family, idle and 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
