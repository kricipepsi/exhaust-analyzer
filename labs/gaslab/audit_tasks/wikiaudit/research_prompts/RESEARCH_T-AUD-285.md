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

## Topic: wiki constants and bounds that the code copies (analyser NOx range, Brettschneider HC term, rich-bias lambda, RPM bound)

Row: T-AUD-285 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-AUD-285_<date>.<tool>.md.
These four values sit in the wiki of a petrol five-gas and OBD-II diagnostic tool (model years 1990-2010), and the code copies them as literals. No prompt has covered them yet. Analyser standards, the Brettschneider papers, workshop manuals, SAE J1979 and OEM documents are the sources wanted.

1. What NOx measurement range do petrol exhaust-gas analyser standards or analyser makers' specifications give for a five-gas workshop analyser (W0064)?
2. In the Brettschneider lambda equation, what coefficient multiplies the HC reading when HC is given in ppm (as hexane or as propane) to form the carbon-balance term in vol %, and how does it follow from the K1 factor (W0085)?
3. When a petrol engine's upstream O2 sensor is poisoned (silicone, silicate or oil) and reads lean so that the ECU enriches, what actual tailpipe lambda and CO values do workshop or research sources report, and what fuel-trim authority limits how far the ECU can enrich (W0334)?
4. What engine speed range do SAE J1979 (PID $0C scaling) or OEM sources give as the plausible bound for a petrol passenger car, and how does it compare with the static bound the tool used before (W0066)?

Sources to try first: OIML R 99 / ISO 3930 and BAR-97 analyser specifications; Brettschneider (1979, Bosch Technische Berichte) and papers that restate his equation; SAE J1979 / ISO 15031-5; the Bosch Automotive Handbook; OEM workshop manuals of 1990-2010 petrol cars; the ASE L1 study guide.

## Claims

| claim_id | source file:line | quantity | value | unit | condition | class | why suspect |
|---|---|---|---|---|---|---|---|
| W0064 | wiki/01_role_boundaries_dna_ingestion.md:119 | analyser NOx measurement range | 0–5 000 | ppm | analyser envelope assumed by GASLab | ANALYSER_SPEC | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0066 | wiki/01_role_boundaries_dna_ingestion.md:124 | old static RPM bound | 0–8000 | rpm | v1 physical_sensor_bounds.json (retired) | INTERNAL_PARAMETER | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0085 | wiki/02_combustion_foundations.md:71 | HC_FACTOR (ppm HC to vol % carbon term) | 0.0025 | per ppm | GASLab lambda4 formula | PHYSICAL_CONSTANT | the standard Brettschneider HC term is K1·HC with HC in ppm hexane × 1e-4 and K1 = 6 (the factor 6 this file states at W0104), i.e. 0.0006 per ppm; 0.0025 is about 4× larger and no source is given |
| W0334 | wiki/04_inter_gas_grammar_validity_gates.md:171 | tailpipe lambda truth | ≈ 0.77–0.85 | - | O2-sensor poisoning, ECU enriching | RULE_OF_THUMB | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
