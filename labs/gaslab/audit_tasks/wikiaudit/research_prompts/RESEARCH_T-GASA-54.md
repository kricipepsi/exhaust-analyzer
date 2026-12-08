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

## Topic: era-specific patterns, limited-scope confidence and the sources appendix (wiki 09-11)

Row: T-GASA-54 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-GASA-54_<date>.<tool>.md.
These claims are diagnostic trip thresholds of a petrol five-gas and OBD-II tool (model years 1990-2010). Emissions research papers do not state them; workshop manuals, OBD documents and analyser makers' guides are the sources wanted.

1. What CO concentration (% vol) do workshop or analyser sources give for a leaky or stuck-open fuel pressure regulator in early fuel-injected petrol engines (W0999), for a thermostat fault (W1003), and as the fault threshold at warm idle with a working catalytic converter (W1084)?
2. What CO2 concentration (% vol) do workshop or analyser sources give for a petrol engine with a stuck-open thermostat (W1006), and as the marginal and fault thresholds at warm idle with a working catalytic converter (W1086, W1087)?
3. What HC concentration (ppm) do workshop or analyser sources give for a worn distributor cap or rotor (W1001), for HC bursts from a weak DIS ignition coil under load (W1009), as the high-HC threshold where downstream gas readings are masked (W1051), and as the marginal and fault thresholds at warm idle with a working catalytic converter (W1080, W1081)?
4. What O2 concentration (% vol) do workshop or analyser sources give for a leaky or stuck-open fuel pressure regulator in early fuel-injected petrol engines (W1000), as the high-O2 threshold where gas-reading interpretation is masked (W1052), and as the marginal and fault thresholds at warm idle with a working catalytic converter (W1089, W1090)?
5. What lambda value do workshop or analyser sources give for a petrol engine with a stuck-open thermostat at idle and 2500 rpm (W1004)?
6. What engine coolant temperature (ECT, °C) after a long drive do workshop or OBD-II sources give as the threshold for a stuck-open thermostat in a petrol engine (W1005)?
7. What minimum timing belt or chain jump (in teeth) do workshop manuals give as the diagnostic threshold for a slipped timing belt or chain causing drivability or emissions faults on a petrol engine (W1008)?

Sources to try first: Bosch Automotive Handbook, OEM workshop manuals of 1990-2010 petrol cars, MOTOR Age five-gas diagnostic articles, ASE L1 study guide, and analyser makers' application notes (Bosch, Snap-on, AVL, Sensors Inc.).

## Claims

| claim_id | source file:line | quantity | value | unit | condition | class | why suspect |
|---|---|---|---|---|---|---|---|
| W0999 | wiki/09_era_specific_patterns.md:42 | CO | > 6 | % vol | leaky / stuck-open FPR (Era 1) | DIAGNOSTIC_THRESHOLD | the atlas gives CO > 3.0 % (W0565) or 2.0–5.0 % (W0668) for the same fault, so > 6 % would miss most cases |
| W1000 | wiki/09_era_specific_patterns.md:42 | O2 | → 0 | % vol | leaky / stuck-open FPR (Era 1) | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1001 | wiki/09_era_specific_patterns.md:43 | HC | > 2000 | ppm | worn distributor cap / rotor | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1003 | wiki/09_era_specific_patterns.md:49 | CO | 3–5 | % vol | stuck-closed thermostat | DIAGNOSTIC_THRESHOLD | a stuck-closed thermostat makes the engine overheat; cold running that never reaches closed loop comes from a stuck-open thermostat (the next row, W1004) |
| W1004 | wiki/09_era_specific_patterns.md:50 | lambda | ≈ 0.97 | - | thermostat stuck open, idle and 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1005 | wiki/09_era_specific_patterns.md:50 | ECT after long drive | < 75 | °C | thermostat stuck open | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1006 | wiki/09_era_specific_patterns.md:50 | CO2 | 13.0–13.5 | % vol | thermostat stuck open | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1008 | wiki/09_era_specific_patterns.md:51 | timing belt / chain jump | 1 | tooth | slipped timing belt / chain | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1009 | wiki/09_era_specific_patterns.md:58 | HC bursts | > 3000 | ppm | weak DIS ignition coil, under load | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1051 | wiki/10_limited_scope_confidence.md:97 | masking rule HC | ≫ 1000 | ppm | RULE_MASKING | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1052 | wiki/10_limited_scope_confidence.md:97 | masking rule O2 | > 3 | % vol | RULE_MASKING | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1080 | wiki/11_sources_appendices.md:55 | HC marginal | 35 – 100 | ppm | idle reference, warm, working cat | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1081 | wiki/11_sources_appendices.md:55 | HC fault | > 100 | ppm | idle reference, warm, working cat | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1084 | wiki/11_sources_appendices.md:56 | CO fault | > 1.0 | % vol | idle reference, warm, working cat | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1086 | wiki/11_sources_appendices.md:57 | CO2 marginal | 13.5 – 14.5 | % vol | idle reference, warm, working cat | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1087 | wiki/11_sources_appendices.md:57 | CO2 fault | < 13.5 | % vol | idle reference, warm, working cat | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1089 | wiki/11_sources_appendices.md:58 | O2 marginal | 0.35 – 1.0 | % vol | idle reference, warm, working cat | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W1090 | wiki/11_sources_appendices.md:58 | O2 fault | > 1.0 | % vol | idle reference, warm, working cat | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
