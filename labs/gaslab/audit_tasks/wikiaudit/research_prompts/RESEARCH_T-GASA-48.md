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

## Topic: fault atlas, valvetrain, EGR and combustion faults (wiki 06b), part 2 of 3

Row: T-GASA-48 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-GASA-48_<date>.<tool>.md.

These claims are diagnostic trip thresholds for a petrol five-gas and OBD-II diagnostic tool covering model years 1990-2010. Emissions research papers do not state these fault-specific workshop thresholds, so workshop manuals, OBD documents, and exhaust-gas analyser makers' guides are the sources wanted.

1. For a petrol engine with advanced cam timing at idle (W0725) and at 2500 rpm (W0731), or with VVT phaser lag at idle (W0744), at 2500 rpm (W0748), and the change from idle to 2500 rpm (W0749), what tailpipe HC concentration or change (in ppm) do workshop, OBD, or five-gas analyser sources give?
2. For a petrol engine with advanced cam timing at idle (W0726) and at 2500 rpm (W0732), what tailpipe CO concentration (in % vol) do workshop or five-gas analyser sources report?
3. For a petrol engine with advanced cam timing at idle (W0727) and at 2500 rpm (W0733), or with VVT phaser lag at idle (W0745), what tailpipe CO2 concentration (in % vol) do workshop or five-gas analyser sources report?
4. For a petrol engine with advanced cam timing at idle (W0728) and at 2500 rpm (W0734), or with VVT phaser lag at idle (W0746), what tailpipe O2 concentration (in % vol) do workshop or five-gas analyser sources report?
5. What tailpipe NOx concentration or rise (in ppm) do workshop, OBD, or five-gas analyser sources give for a petrol engine with advanced cam timing at idle (W0729) and at 2500 rpm (W0735), for EGR stuck closed under load (W0738), at idle (W0739), at 2500 rpm (W0740), and the idle-to-2500-rpm rise (W0741), and for EGR stuck open (W0742)?
6. What exhaust lambda value do workshop, OBD, or five-gas analyser sources report for a petrol engine with retarded cam timing on a MAF-equipped engine at 2500 rpm (W0723), advanced cam timing at idle (W0730) and at 2500 rpm (W0736), and VVT phaser lag at idle (W0747)?
7. For a petrol MAF-equipped engine with retarded cam timing (W0724), what positive ECU fuel trim percentage do OEM workshop manuals or OBD-II diagnostic guides report?

Sources to try first: Bosch Automotive Handbook, OEM workshop manuals of 1990-2010 petrol cars, MOTOR / MOTOR Age five-gas diagnostic articles, ASE L1 study guide, analyser makers' application notes (Bosch, Snap-on, AVL, Sensors Inc.), and EPA or CARB I/M manuals.

## Claims

| claim_id | source file:line | quantity | value | unit | condition | class | why suspect |
|---|---|---|---|---|---|---|---|
| W0723 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:48 | lambda | 1.03–1.09 | - | CAM_TIMING_RETARDED_MAF, 2500 rpm | DIAGNOSTIC_THRESHOLD | λ falls from 1.08–1.18 at idle (W0717) to 1.03–1.09, which is normalisation, not the persists-or-worsens tell of the discriminator (wiki 06b line 49) |
| W0724 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:49 | MAF ECU positive fuel trims | +22 % to +42 % | % | CAM_TIMING_RETARDED_MAF | DIAGNOSTIC_THRESHOLD | +42 % is beyond the ±25 % trim rail (W0347) and usual ECU trim authority |
| W0725 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:53 | HC | 250–600 | ppm | CAM_TIMING_ADVANCED, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0726 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:53 | CO | 0.20–0.80 | % vol | CAM_TIMING_ADVANCED, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0727 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:53 | CO2 | 10.0–12.5 | % vol | CAM_TIMING_ADVANCED, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0728 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:53 | O2 | 1.20–2.50 | % vol | CAM_TIMING_ADVANCED, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0729 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:53 | NOx | 10–40 | ppm | CAM_TIMING_ADVANCED, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0730 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:53 | lambda | 1.03–1.08 | - | CAM_TIMING_ADVANCED, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0731 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:54 | HC | 100–300 | ppm | CAM_TIMING_ADVANCED, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0732 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:54 | CO | 0.15–0.50 | % vol | CAM_TIMING_ADVANCED, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0733 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:54 | CO2 | 12.0–14.0 | % vol | CAM_TIMING_ADVANCED, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0734 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:54 | O2 | 0.80–1.80 | % vol | CAM_TIMING_ADVANCED, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0735 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:54 | NOx | 300–900 | ppm | CAM_TIMING_ADVANCED, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0736 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:54 | lambda | 1.01–1.05 | - | CAM_TIMING_ADVANCED, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0738 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:59 | NOx | > 1000 | ppm | EGR_STUCK_CLOSED, under load | DIAGNOSTIC_THRESHOLD | as W0438: wiki 03 calls 500–1500 ppm healthy under load (W0226) |
| W0739 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:61 | NOx | ~1200 | ppm | EGR_STUCK_CLOSED, idle | DIAGNOSTIC_THRESHOLD | EGR is normally closed at idle, so a stuck-closed valve should not raise idle NOx; ~1200 ppm is twelve times the healthy idle ceiling < 100 ppm (W0223) |
| W0740 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:61 | NOx | > 2500–3000 | ppm | EGR_STUCK_CLOSED, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0741 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:61 | NOx rise idle to 2500 rpm (decisive) | Δ > 1500 | ppm | EGR_STUCK_CLOSED | DIAGNOSTIC_THRESHOLD | the stated example ~1200 → 2500 ppm is a rise of only 1300 ppm, below the 1500 ppm decisive delta on the same line |
| W0742 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:61 | NOx | ≈ 0 | ppm | EGR_STUCK_OPEN | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0744 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:82 | HC | 400 | ppm | VVT phaser lag, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0745 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:82 | CO2 | 12.2 | % vol | VVT phaser lag, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0746 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:82 | O2 | 1.1 | % vol | VVT phaser lag, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0747 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:82 | lambda | 1.04 | - | VVT phaser lag, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0748 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:82 | HC | 50 | ppm | VVT phaser lag, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0749 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:82 | HC change idle to 2500 rpm | Δ ≈ −350 | ppm | VVT phaser lag | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
