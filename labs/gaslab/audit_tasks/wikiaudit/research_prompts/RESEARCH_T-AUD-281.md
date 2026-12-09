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

## Topic: DTCLab freeze-frame and history thresholds, and the wired corpus thresholds

Row: T-AUD-281 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-AUD-281_<date>.<tool>.md.
These are literal values in the code of a petrol five-gas and OBD-II diagnostic tool (model years 1990-2010):
thresholds, typical ranges, constants or input bounds. The code names no primary source for them. Workshop manuals,
SAE J1979/J1930 or OBD documents and analyser makers' guides are the sources wanted.

1. What engine coolant temperature (ECT) threshold separates cold-start or un-warmed operation from a warmed-up petrol engine (`RK0092`, `RK0098`), and what ambient air temperature threshold defines an extreme cold condition (`RK0093`) in OBD-II diagnostics?
2. At key-on with zero engine speed, what maximum temperature divergence between intake air temperature (IAT) and engine coolant temperature (ECT) indicates sensor thermal skew (`RK0096`), and what engine speed (RPM) ceiling defines cranking or stall (`RK0097`)?
3. For 1990-2010 petrol OBD-II diagnostics, what calculated engine load and engine speed (RPM) thresholds define engine lugging or high-load at low RPM (`RK0094`, `RK0095`), idle context (`RK0099`, `RK0100`), and high-load context (`RK0101`, `RK0102`)?
4. In SAE J1979 Mode $06 on-board monitoring, what percentage-of-span margin from a test limit is used to flag a passing monitor result as marginal (`RK0103`)?
5. In OBD-II / CARB EVAP monitoring (SAE J1979 Mode $06 MID $31 and MID $32), what nominal leak orifice diameters define the small leak test (`RK0128`) and the very small leak test (`RK0129`)?
6. For a switching narrowband zirconia oxygen sensor on a petrol engine, what air-fuel equivalence ratio (lambda) values mark the lean cutoff (`RK0215`) and the rich cutoff (`RK0217`) around stoichiometry?

Sources to try first: SAE J1979 (OBD-II diagnostic test modes including Mode $06) and SAE J1930, CARB OBD-II / EPA I/M technical manuals, OEM workshop manuals for 1990-2010 petrol cars, the Bosch Automotive Handbook, and the ASE L1 Advanced Engine Performance study guide.

## Claims

| claim_id | source file:line | quantity | value | unit | condition | class | why suspect |
|---|---|---|---|---|---|---|---|
| RK0092 | labs/dtclab/dtclab/core/freeze_frame_extractor.py:98 | freeze-frame warmup coolant threshold | < 60 | °C | ff_ect_warmup flag | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: DTC_WIKI.md §3 |
| RK0093 | labs/dtclab/dtclab/core/freeze_frame_extractor.py:105 | extreme cold ambient threshold | < -10 | °C | cold ambient freeze-frame flag | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: DTC_WIKI.md §8.2 |
| RK0094 | labs/dtclab/dtclab/core/freeze_frame_extractor.py:139 | lug/high-load freeze-frame load threshold | > 70 | % | with RPM < 1500 | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: DTC_VOCABULARY.md §12.3 |
| RK0095 | labs/dtclab/dtclab/core/freeze_frame_extractor.py:139 | lug/high-load freeze-frame RPM ceiling | < 1500 | rpm | with load > 70% | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: DTC_VOCABULARY.md §12.3 |
| RK0096 | labs/dtclab/dtclab/core/freeze_frame_extractor.py:149 | IAT vs ECT thermal-skew divergence | > 30 | °C | /IAT - ECT/ > 30°C at key-on RPM == 0 | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: DTC_VOCABULARY.md §12.3 |
| RK0097 | labs/dtclab/dtclab/core/freeze_frame_extractor.py:166 | cranking/stall freeze-frame RPM ceiling | <= 180 | rpm | key-on cranking context | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: DTC_VOCABULARY.md §12.3 |
| RK0098 | labs/dtclab/dtclab/core/historical_context_classifier.py:27 | cold-start coolant threshold | < 60 | °C | historical context cold start | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: DTC_VOCABULARY.md §9 |
| RK0099 | labs/dtclab/dtclab/core/historical_context_classifier.py:30 | idle context RPM ceiling | < 1000 | rpm | with load < 25% | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: DTC_VOCABULARY.md §9 |
| RK0100 | labs/dtclab/dtclab/core/historical_context_classifier.py:30 | idle context load ceiling | < 30 | % | with RPM < 1000 | DIAGNOSTIC_THRESHOLD | RESOLVED T-AUD-92 (was < 25; TW0108 < 30); the code cites: DTC_VOCABULARY.md §9 |
| RK0101 | labs/dtclab/dtclab/core/historical_context_classifier.py:33 | high-load context RPM floor | > 2000 | rpm | with load > 45% | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: DTC_VOCABULARY.md §9 |
| RK0102 | labs/dtclab/dtclab/core/historical_context_classifier.py:33 | high-load context load floor | > 70 | % | with RPM > 2000 | DIAGNOSTIC_THRESHOLD | RESOLVED T-AUD-92 (was > 45; TW0033 70); the code cites: DTC_VOCABULARY.md §9 |
| RK0103 | labs/dtclab/dtclab/core/mode06_evaluator.py:49 | Mode $06 marginal pass margin threshold | <= 15 | % | margin <= 15% of span flagged marginal | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: DTC_VOCABULARY.md §7 |
| RK0128 | labs/dtclab/dtclab/config/mode_06_hex_dictionary.json:11 | EVAP leak test orifice nominal diameter | 0.040 | in | MID $31 EVAP small leak test | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: DTC_VOCABULARY.md §13.2 |
| RK0129 | labs/dtclab/dtclab/config/mode_06_hex_dictionary.json:12 | EVAP leak test orifice nominal diameter | 0.020 | in | MID $32 EVAP very small leak test | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: DTC_VOCABULARY.md §13.2 |
| RK0215 | apps/wired/v7/load_corpus.py:307 | narrowband lean lambda cutoff | > 1.01 | - | lambda > 1.01 mapped to 0.25 V narrowband | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22) |
| RK0217 | apps/wired/v7/load_corpus.py:309 | narrowband rich lambda cutoff | < 0.99 | - | lambda < 0.99 mapped to 0.70 V narrowband | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22) |
