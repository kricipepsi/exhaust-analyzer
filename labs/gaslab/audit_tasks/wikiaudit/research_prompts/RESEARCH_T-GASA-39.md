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

## Topic: inter-gas grammar and validity gates (wiki 04), part 2 of 2

Row: T-GASA-39 (2026-12-08). Answer goes to C:/4DApp/external_research/answers/T-GASA-39_<date>.<tool>.md.

These claims are diagnostic trip thresholds of a petrol five-gas and OBD-II tool (model years 1990-2010). Emissions research papers do not state them; workshop manuals, OBD documents and analyser makers' guides are the sources wanted.

1. For a petrol engine with advanced cam timing where NOx rises at 2500 rpm, what tailpipe O2 (% vol) band (W0314) and lambda band (W0315) do workshop or analyser sources state?
2. For a Speed-Density (MAP) petrol engine with retarded cam timing, what tailpipe CO (% vol) band (W0317), O2 (% vol) level (W0318), lambda band (W0319), and OBD fuel-trim (%) range (W0321) do workshop or OBD diagnostic sources give?
3. What tailpipe HC (ppm) threshold (W0322) and O2 (% vol) threshold (W0323) do workshop or analyser guides use to flag wrong valve timing on a petrol engine?
4. When comparing tailpipe analyser lambda against ECU-reported lambda on a petrol engine, what Δλ bands or thresholds define agreement (W0324), a borderline mismatch (W0325), and a definite mismatch / perception contradiction (W0326, W0345)?
5. What Δλ divergence magnitude between tailpipe and ECU lambda points to an upstream exhaust air leak when gases look otherwise normal (W0342), and what Δλ threshold with high CO points to O2-sensor bias or chased misfire (W0343)?
6. At idle on a petrol engine, what valid combustion-triangle sum (% vol of CO2 + CO + O2 or equivalent gas-sum rail) band (W0344), suspicious idle NOx (ppm) threshold (W0346), and STFT/LTFT fuel-trim (%) rail (W0347) do workshop, OBD, or analyser sources state?
7. During cranking on a petrol non-starter, what tailpipe CO2 (% vol) or CO (% vol) thresholds distinguish an invalid running-combustion sample (W0348), rich misfire (W0349), lean misfire (W0350), and incomplete combustion (W0351)?

Sources to try first: Bosch Automotive Handbook, OEM workshop manuals of 1990-2010 petrol cars, MOTOR or MOTOR Age five-gas diagnostic articles, ASE L1 study guide, analyser makers' application notes (Bosch, Snap-on, AVL, Sensors Inc.), SAE J1979 or J1930, and EPA or CARB I/M manuals.

## Claims

| claim_id | source file:line | quantity | value | unit | condition | class | why suspect |
|---|---|---|---|---|---|---|---|
| W0314 | wiki/04_inter_gas_grammar_validity_gates.md:142 | O2 band | 1.2–2.5 | % vol | CAM_TIMING_ADVANCED, NOx rises at 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0315 | wiki/04_inter_gas_grammar_validity_gates.md:142 | lambda band | 1.03–1.08 | - | CAM_TIMING_ADVANCED, NOx rises at 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0317 | wiki/04_inter_gas_grammar_validity_gates.md:145 | CO band | 3.5–7.0 | % vol | CAM_TIMING_RETARDED_MAP (Speed-Density) | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0318 | wiki/04_inter_gas_grammar_validity_gates.md:145 | O2 | ≈ 0 | % vol | CAM_TIMING_RETARDED_MAP (Speed-Density) | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0319 | wiki/04_inter_gas_grammar_validity_gates.md:145 | lambda band | 0.75–0.88 | - | CAM_TIMING_RETARDED_MAP (Speed-Density) | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0321 | wiki/04_inter_gas_grammar_validity_gates.md:147 | OBD fuel trims | −27…−45 | % | CAM_TIMING_RETARDED_MAP | DIAGNOSTIC_THRESHOLD | trims of −27 to −45 % exceed the ±25 % trim rail stated in the same file (W0347) and the usual ECU trim authority of about ±25–30 % |
| W0322 | wiki/04_inter_gas_grammar_validity_gates.md:150 | WVT code rule HC | > 1000 | ppm | ontology / resolution.py WVT (current code) | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0323 | wiki/04_inter_gas_grammar_validity_gates.md:150 | WVT code rule O2 | > 5.0 | % vol | ontology / resolution.py WVT (current code) | DIAGNOSTIC_THRESHOLD | contradicts the wiki WVT rule O2 > 2.0 % (W0311); the wiki says the re-binding is pending |
| W0324 | wiki/04_inter_gas_grammar_validity_gates.md:158 | lambda mismatch agree band | ≤ 0.05 | - (Δλ) | analyser vs ECU lambda | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0325 | wiki/04_inter_gas_grammar_validity_gates.md:159 | lambda mismatch borderline band | 0.05 – 0.08 | - (Δλ) | analyser vs ECU lambda | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0326 | wiki/04_inter_gas_grammar_validity_gates.md:160 | lambda mismatch threshold | > 0.08 | - (Δλ) | analyser vs ECU lambda | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0342 | wiki/04_inter_gas_grammar_validity_gates.md:175 | divergence pointing to leak | ≈ 0.05–0.10 | - (Δλ) | normal-looking gases | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0343 | wiki/04_inter_gas_grammar_validity_gates.md:175 | divergence pointing to sensor bias / chased misfire | > 0.15 | - (Δλ) | high CO | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0344 | wiki/04_inter_gas_grammar_validity_gates.md:179 | triangle VALID band | 14–16 | % vol | idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0345 | wiki/04_inter_gas_grammar_validity_gates.md:180 | lambda mismatch threshold | ±0.08 | - (Δλ) | analyser vs ECU lambda | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0346 | wiki/04_inter_gas_grammar_validity_gates.md:181 | idle NOx suspicious | > ~1000 | ppm | idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0347 | wiki/04_inter_gas_grammar_validity_gates.md:182 | fuel trim rail | ±25 | % | STFT/LTFT at idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0348 | wiki/04_inter_gas_grammar_validity_gates.md:190 | cranking CO2 invalid | ≥ 8.0 | % vol | CRANKING bucket (will not start) | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0349 | wiki/04_inter_gas_grammar_validity_gates.md:191 | cranking CO for RICH_MISFIRE | ≥ 1.5 | % vol | CRANKING bucket (will not start) | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0350 | wiki/04_inter_gas_grammar_validity_gates.md:192 | cranking CO2 for LEAN_MISFIRE | < 5.0 | % vol | CRANKING bucket (will not start) | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0351 | wiki/04_inter_gas_grammar_validity_gates.md:193 | cranking CO2 for INCOMPLETE_COMBUSTION | 5.0 ≤ x < 8.0 | % vol | CRANKING bucket (will not start) | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
