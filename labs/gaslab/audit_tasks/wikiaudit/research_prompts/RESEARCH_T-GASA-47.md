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

## Topic: fault atlas, valvetrain, EGR and combustion faults (wiki 06b), part 1 of 3

Row: T-GASA-47 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-GASA-47_<date>.<tool>.md.
These claims are diagnostic trip thresholds for a petrol five-gas and OBD-II diagnostic tool (model years 1990-2010), covering retarded cam timing on MAP- and MAF-equipped petrol engines. Emissions research papers generally do not state these workshop-level fault signatures and thresholds. Workshop manuals, OBD documents, and exhaust-gas analyser makers' guides are the sources wanted.

1. For a petrol engine (model years 1990-2010) with retarded cam timing, what tailpipe HC concentration (ppm) do workshop or analyser sources report at idle and at 2500 rpm on a MAP-equipped engine (W0697, W0703) and on a MAF-equipped engine (W0712, W0718)?
2. For a petrol engine with retarded cam timing, what tailpipe CO concentration (% vol) do sources give at idle and at 2500 rpm on a MAP-equipped engine (W0698, W0704) and on a MAF-equipped engine (W0713, W0719)?
3. For a petrol engine with retarded cam timing, what tailpipe CO2 concentration (% vol) do sources give at idle and at 2500 rpm on a MAP-equipped engine (W0699, W0705) and on a MAF-equipped engine (W0714, W0720)?
4. For a petrol engine with retarded cam timing, what tailpipe O2 concentration (% vol) do sources give at idle and at 2500 rpm on a MAP-equipped engine (W0700, W0706) and on a MAF-equipped engine (W0715, W0721), and does O2 rise or fall between idle and 2500 rpm on a MAF-equipped engine?
5. For a petrol engine with retarded cam timing, what tailpipe NOx concentration (ppm) do sources give at idle and at 2500 rpm on a MAP-equipped engine (W0701, W0707) and on a MAF-equipped engine (W0716, W0722)?
6. For a petrol engine with retarded cam timing, what exhaust lambda value do sources report at idle and at 2500 rpm on a MAP-equipped engine (W0702, W0708) and at idle on a MAF-equipped engine (W0717)?
7. For a MAP-equipped petrol engine with retarded cam timing, what OBD-II total fuel trim (%) do workshop manuals or OBD diagnostic guides report at idle (W0710) and at stress idle (W0711), including whether fuel trim exceeds typical ECU trim authority limits?

Sources to try first: MOTOR or MOTOR Age five-gas diagnostic articles, OEM workshop manuals of 1990-2010 petrol cars, the ASE L1 Advanced Engine Performance study guide, analyser makers' application notes (Bosch, Snap-on, AVL, Sensors Inc.), and the Bosch Automotive Handbook.

## Claims

| claim_id | source file:line | quantity | value | unit | condition | class | why suspect |
|---|---|---|---|---|---|---|---|
| W0697 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:41 | HC | 400–1200 | ppm | CAM_TIMING_RETARDED_MAP, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0698 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:41 | CO | 3.5–7.0 | % vol | CAM_TIMING_RETARDED_MAP, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0699 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:41 | CO2 | 8.0–10.5 | % vol | CAM_TIMING_RETARDED_MAP, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0700 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:41 | O2 | < 0.5 | % vol | CAM_TIMING_RETARDED_MAP, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0701 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:41 | NOx | 0–10 | ppm | CAM_TIMING_RETARDED_MAP, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0702 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:41 | lambda | 0.75–0.88 | - | CAM_TIMING_RETARDED_MAP, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0703 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:42 | HC | 200–600 | ppm | CAM_TIMING_RETARDED_MAP, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0704 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:42 | CO | 1.5–4.5 | % vol | CAM_TIMING_RETARDED_MAP, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0705 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:42 | CO2 | 11.0–13.0 | % vol | CAM_TIMING_RETARDED_MAP, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0706 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:42 | O2 | < 0.5 | % vol | CAM_TIMING_RETARDED_MAP, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0707 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:42 | NOx | 100–400 | ppm | CAM_TIMING_RETARDED_MAP, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0708 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:42 | lambda | 0.85–0.95 | - | CAM_TIMING_RETARDED_MAP, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0710 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:43 | total fuel trim | −27 % to −45 % | % | CAM_TIMING_RETARDED_MAP, idle | DIAGNOSTIC_THRESHOLD | as W0321: beyond the ±25 % trim rail (W0347) and usual ECU trim authority |
| W0711 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:43 | total fuel trim | −18 % to −27 % | % | CAM_TIMING_RETARDED_MAP, stress idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0712 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:47 | HC | 300–900 | ppm | CAM_TIMING_RETARDED_MAF, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0713 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:47 | CO | 0.10–0.50 | % vol | CAM_TIMING_RETARDED_MAF, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0714 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:47 | CO2 | 9.0–11.5 | % vol | CAM_TIMING_RETARDED_MAF, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0715 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:47 | O2 | 2.0–4.5 | % vol | CAM_TIMING_RETARDED_MAF, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0716 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:47 | NOx | 0–15 | ppm | CAM_TIMING_RETARDED_MAF, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0717 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:47 | lambda | 1.08–1.18 | - | CAM_TIMING_RETARDED_MAF, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0718 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:48 | HC | 150–400 | ppm | CAM_TIMING_RETARDED_MAF, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0719 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:48 | CO | 0.10–0.30 | % vol | CAM_TIMING_RETARDED_MAF, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0720 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:48 | CO2 | 11.5–13.5 | % vol | CAM_TIMING_RETARDED_MAF, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0721 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:48 | O2 | 1.0–2.5 | % vol | CAM_TIMING_RETARDED_MAF, 2500 rpm | DIAGNOSTIC_THRESHOLD | the discriminator and wiki 04 say the signature persists or worsens at 2500 rpm (wiki 06b line 49, W0312), yet O2 falls from 2.0–4.5 % at idle (W0715) to 1.0–2.5 % |
| W0722 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:48 | NOx | 150–500 | ppm | CAM_TIMING_RETARDED_MAF, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
