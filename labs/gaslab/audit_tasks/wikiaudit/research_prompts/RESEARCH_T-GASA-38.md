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

## Topic: inter-gas grammar and validity gates (wiki 04), part 1 of 2

Row: T-GASA-38 (2026-12-08). Answer goes to C:/4DApp/external_research/answers/T-GASA-38_<date>.<tool>.md.
These claims are diagnostic trip thresholds for a petrol five-gas and OBD-II diagnostic tool covering model years 1990-2010. Emissions research papers do not state these shop-floor thresholds; workshop manuals, OBD documents, and exhaust-gas analyser makers' guides are the sources wanted.

1. What exhaust-gas sum thresholds and bands (`CO + CO2 + O2` or `CO + CO2`) do workshop or analyser guides specify for a valid running-engine petrol sample, an undiluted sample, an external-oxygen suspect sample, and invalid low or high samples (W0281, W0282, W0283, W0284, W0285, W0287, W0292)?
2. What short-term fuel trim (STFT) behaviour is expected when a sampling leak raises analyser O2, and what O2 reading is expected when the probe tip is blocked in a sealed sampling system (W0294, W0295)?
3. What CO level is expected in a lean petrol mixture, and what HC, O2, and NOx thresholds are used for masking rules in five-gas petrol diagnostics (W0296, W0299, W0300, W0301)?
4. When CO and O2 are both elevated (collision), what O2 threshold and what exhaust-gas sum ranges distinguish a rich misfire from downstream exhaust air ingress (W0297, W0298, W0304, W0305, W0306)?
5. What HC and O2 thresholds define the lean or mixed branch in five-gas validity cross-checks (W0310, W0311)?
6. What exhaust O2 and lambda bands do five-gas or OBD petrol diagnostic guides give for retarded cam timing that persists at 2500 rpm (W0312, W0313)?

Sources to try first: Bosch Automotive Handbook, MOTOR Age five-gas diagnostic articles, ASE L1 study guide, analyser makers' application notes (Bosch, Snap-on, AVL, Sensors Inc.), OEM workshop manuals for 1990-2010 petrol cars, SAE J1979 / J1930, and EPA or CARB I/M manuals.

## Claims

| claim_id | source file:line | quantity | value | unit | condition | class | why suspect |
|---|---|---|---|---|---|---|---|
| W0281 | wiki/04_inter_gas_grammar_validity_gates.md:48 | triangle VALID band | 14.0 – 16.0 | % vol | running-engine sample | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0282 | wiki/04_inter_gas_grammar_validity_gates.md:49 | triangle EXTERNAL_O2_SUSPECT band | 16.0 – 18.0 | % vol | running-engine sample | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0283 | wiki/04_inter_gas_grammar_validity_gates.md:50 | triangle INVALID low | < 14.0 | % vol | running-engine sample | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0284 | wiki/04_inter_gas_grammar_validity_gates.md:51 | triangle INVALID high | > 18.0 | % vol | running-engine sample | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0285 | wiki/04_inter_gas_grammar_validity_gates.md:53 | triangle VALID band | [14,16] | % vol | running-engine sample | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0287 | wiki/04_inter_gas_grammar_validity_gates.md:57 | dilution gate CO+CO2 | > 6 | % vol | undiluted sample | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0292 | wiki/04_inter_gas_grammar_validity_gates.md:67 | triangle sum non-halting window | 14–18 | % vol | running-engine sample | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0294 | wiki/04_inter_gas_grammar_validity_gates.md:76 | STFT with sampling leak | ≈ 0 | % | high analyser O2 | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0295 | wiki/04_inter_gas_grammar_validity_gates.md:76 | O2 under probe occlusion | near 0 | % vol | probe tip blocked, sealed sampling system | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0296 | wiki/04_inter_gas_grammar_validity_gates.md:88 | CO in lean | ≈ 0 | % vol | lean mixture | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0297 | wiki/04_inter_gas_grammar_validity_gates.md:89 | triangle sum for rich misfire | ≈ 15 | % vol | CO and O2 both high (COLLISION) | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0298 | wiki/04_inter_gas_grammar_validity_gates.md:89 | triangle sum for downstream ingress | > 16 | % vol | CO and O2 both high (COLLISION) | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0299 | wiki/04_inter_gas_grammar_validity_gates.md:118 | masking rule HC | > 1000 | ppm | RULE_MASKING | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0300 | wiki/04_inter_gas_grammar_validity_gates.md:118 | masking rule O2 | > 3.0 | % vol | RULE_MASKING | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0301 | wiki/04_inter_gas_grammar_validity_gates.md:118 | masking rule NOx | < 50 | ppm | RULE_MASKING | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0304 | wiki/04_inter_gas_grammar_validity_gates.md:127 | collision rule O2 | > 2.0 | % vol | RULE_COLLISION, CO > tier_max | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0305 | wiki/04_inter_gas_grammar_validity_gates.md:128 | collision triangle for RICH_MISFIRE | 14 – 16 | % vol | RULE_COLLISION | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0306 | wiki/04_inter_gas_grammar_validity_gates.md:129 | collision triangle for EXHAUST_AIR_LEAK | > 16 | % vol | RULE_COLLISION | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0310 | wiki/04_inter_gas_grammar_validity_gates.md:140 | WVT lean/mixed HC | > 1000 | ppm | RULE_WVT lean/mixed branch | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0311 | wiki/04_inter_gas_grammar_validity_gates.md:140 | WVT lean/mixed O2 | > 2.0 | % vol | RULE_WVT lean/mixed branch | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0312 | wiki/04_inter_gas_grammar_validity_gates.md:141 | O2 band | 2.0–4.5 | % vol | CAM_TIMING_RETARDED_MAF, persists at 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0313 | wiki/04_inter_gas_grammar_validity_gates.md:141 | lambda band | 1.08–1.18 | - | CAM_TIMING_RETARDED_MAF, persists at 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
