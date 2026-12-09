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

## Topic: GASLab code thresholds (`resolution.py`, `rule_engine.py`)

Row: T-AUD-268 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-AUD-268_<date>.<tool>.md.
These are literal values in the code of a petrol five-gas and OBD-II diagnostic tool (model years 1990-2010): thresholds, typical ranges, constants or input bounds. The code names no primary source for them. Workshop manuals, SAE J1979/J1930 or OBD documents and analyser makers' guides are the sources wanted.

1. What tailpipe HC concentration or range (in ppm) do workshop or five-gas diagnostic sources give at 2500 rpm for retarded camshaft timing with high manifold pressure (GK0078, GK0183), at idle for worn valve stem seals (GK0091), and at 2500 rpm for general mechanical engine wear (GK0102)?
2. What tailpipe CO concentration or upper bound (in % vol) do published sources state at 2500 rpm for retarded camshaft timing (GK0079, GK0184), and what minimum CO presence threshold (in % vol) indicates partial combustion or a lean/mixed branch in petrol five-gas diagnostics (GK0157)?
3. What tailpipe CO concentration (in % vol) do analyser guides or workshop manuals report at idle (GK0105) and at 2500 rpm (GK0106) when engine oil enters the exhaust or intake via a leaking turbocharger seal?
4. What exhaust lambda range do five-gas or OEM diagnostic sources give at idle (GK0107) and at 2500 rpm (GK0108) for a leaking turbocharger oil seal, and what lambda deviation occurs at 2500 rpm under severe oil burning (GK0111)?
5. What exhaust lambda range do five-gas diagnostic sources report at 2500 rpm when an intake vacuum leak normalises at raised engine speed (GK0059), and at 2500 rpm for worn valve stem seals (GK0094)?
6. What true chemical exhaust lambda range do OEM sensor guides or diagnostic references report when an upstream wideband oxygen sensor is biased high in a petrol engine (GK0147)?

Sources to try first: Bosch Automotive Handbook, OEM workshop manuals of 1990-2010 petrol cars, MOTOR or MOTOR Age five-gas diagnostic articles, the ASE L1 study guide, analyser makers' application notes (Bosch, Snap-on, AVL, Sensors Inc.), and SAE J1979 or J1930.

## Claims

| claim_id | source file:line | quantity | value | unit | condition | class | why suspect |
|---|---|---|---|---|---|---|---|
| GK0059 | labs/gaslab/gaslab/resolution.py:347 | lambda | 0.985 – 1.015 | - | lean family, 2500 rpm (vacuum leak normalises) | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: wiki: GAS_WIKI §8.9 - lambda normalises toward 1.0 |
| GK0078 | labs/gaslab/gaslab/resolution.py:415 | HC | ≥ 200 | ppm | CAM_TIMING_RETARDED_MAP, 2500 rpm (upper bound _CAM_MAP_HC_MAX_2500 = 600) | DIAGNOSTIC_THRESHOLD | W0703 gives HC 200–600 ppm at 2500 rpm; the code keeps the 200 floor, drops 600 and caps at the Euro HC ceiling, which is 200 ppm for Euro 3–5 (K0062–K0064), so the window collapses to exactly 200 ppm; T-AUD-23c: covered by T-GASA-FEURO; RESOLVED T-GASA-19: window 200-600 (W0703); the code cites: wiki: GASWIKI-06B §FAULT_CAM_TIMING_RETARDED_MAP (2500) |
| GK0079 | labs/gaslab/gaslab/resolution.py:417 | CO upper bound | ≤ 4.5 | % vol | CAM_TIMING_RETARDED_MAP, 2500 rpm (lower bound _rich_co_ceiling: 1.5 default, W0704) | DIAGNOSTIC_THRESHOLD | W0704 gives CO 1.5–4.5 % at 2500 rpm; the code takes the Euro idle CO ceiling (0.2–4.5 %, K0060–K0064) as the lower bound, not 1.5 %; the cited vocab §10.2 holds no 4.5 % value; T-AUD-23c: covered by T-GASA-FEURO; RESOLVED T-GASA-19: floor 1.5 (W0704); the code cites: vocab: GAS_VOCABULARY §10.2 |
| GK0091 | labs/gaslab/gaslab/resolution.py:462 | HC | 75 – 500 | ppm | mechanical wear router, WORN_VALVE_SEALS, idle | DIAGNOSTIC_THRESHOLD | the register gives 300–500 ppm (W0573, W0639); 75 comes from the v1 range 75–250 that the wiki marks superseded (W0586); T-AUD-23c: fallback bound, folded into T-GASA-FEURO; not in T-GASA-19: moved to T-GASA-20; the code cites: wiki: GASWIKI-06A §FAULT_WORN_VALVE_SEALS physics — v1 75–250 and v2 300–500 are one fault at two severities |
| GK0094 | labs/gaslab/gaslab/resolution.py:466 | lambda | 0.96 – 1.0 | - | WORN_VALVE_SEALS, 2500 rpm | DIAGNOSTIC_THRESHOLD | W0642 gives λ 0.96 at idle rising to 1.0 at 2500 rpm and W0582 gives λ ~1.0 at 2500 rpm; the code takes the idle value 0.96 as the floor of the 2500 rpm window; T-AUD-23c: fallback bound, folded into T-GASA-FEURO; not in T-GASA-19: moved to T-GASA-20; the code cites: wiki: GASWIKI-06A §CONCEPT_RPM_DIFFERENTIAL_DISCRIMINATOR |
| GK0102 | labs/gaslab/gaslab/resolution.py:481 | HC | 150 – 300 | ppm | WORN_ENGINE, 2500 rpm (HC ~ unchanged) | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: wiki: GASWIKI-06A §CONCEPT_RPM_DIFFERENTIAL_DISCRIMINATOR |
| GK0105 | labs/gaslab/gaslab/resolution.py:490 | CO | ≤ 0.10 | % vol | POA turbo-seal sub-mode, idle (CO ≈ 0) | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: wiki: GASWIKI-06A §CONCEPT_RPM_DIFFERENTIAL_DISCRIMINATOR |
| GK0106 | labs/gaslab/gaslab/resolution.py:491 | CO | ≤ 0.10 | % vol | POA turbo-seal sub-mode, 2500 rpm (CO ≈ 0) | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: wiki: GASWIKI-06A §CONCEPT_RPM_DIFFERENTIAL_DISCRIMINATOR |
| GK0107 | labs/gaslab/gaslab/resolution.py:492 | lambda | 0.995 – 1.005 | - | POA turbo-seal sub-mode, idle (λ stoich) | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: wiki: GASWIKI-06A §CONCEPT_RPM_DIFFERENTIAL_DISCRIMINATOR |
| GK0108 | labs/gaslab/gaslab/resolution.py:493 | lambda | 0.995 – 1.005 | - | POA turbo-seal sub-mode, 2500 rpm (λ stoich) | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: wiki: GASWIKI-06A §CONCEPT_RPM_DIFFERENTIAL_DISCRIMINATOR |
| GK0111 | labs/gaslab/gaslab/resolution.py:499 | lambda | < 0.95 or > 1.05 | - | POA severe oil burning, 2500 rpm (λ mismatch) | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: wiki: GASWIKI-06A §CONCEPT_RPM_DIFFERENTIAL_DISCRIMINATOR |
| GK0147 | labs/gaslab/gaslab/rule_engine.py:190 | lambda (chem) | 1.12 – 1.18 | - | O2_SENSOR_BIASED_HIGH, wideband upstream sensor | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: wiki: GASWIKI-05 §7.15 |
| GK0157 | labs/gaslab/gaslab/rule_engine.py:322 | CO present | > 0.0 | % vol | RULE_WVT lean/mixed branch | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: wiki: GAS_WIKI §8.6 |
| GK0183 | labs/gaslab/gaslab/rule_engine.py:400 | HC | ≥ 200 | ppm | CAM_TIMING_RETARDED_MAP rich fallback, 2500 rpm (upper bound _CAM_MAP_HC_MAX_2500 = 600) | DIAGNOSTIC_THRESHOLD | as K0087: W0703 gives HC 200–600 ppm at 2500 rpm; with the Euro 3–5 HC ceiling of 200 ppm the window collapses to exactly 200 ppm; T-AUD-23c: covered by T-GASA-FEURO; RESOLVED T-GASA-19: window 200-600 (W0703); the code cites: wiki: GASWIKI-06B §FAULT_CAM_TIMING_RETARDED_MAP (2500) |
| GK0184 | labs/gaslab/gaslab/rule_engine.py:402 | CO upper bound | ≤ 4.5 | % vol | CAM_TIMING_RETARDED_MAP rich fallback, 2500 rpm (lower bound _rich_co_ceiling: 1.5 default, W0704) | DIAGNOSTIC_THRESHOLD | as K0088: W0704 gives CO 1.5–4.5 % at 2500 rpm; the code takes the Euro idle CO ceiling (0.2–4.5 %) as the lower bound, not 1.5 %; T-AUD-23c: covered by T-GASA-FEURO; RESOLVED T-GASA-19: floor 1.5 (W0704); the code cites: wiki: GAS_WIKI §4.10, §7.24 |
