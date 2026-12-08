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

## Topic: fault atlas, valvetrain, EGR and combustion faults (wiki 06b), part 3 of 3

Row: T-GASA-49 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-GASA-49_<date>.<tool>.md.

These claims are diagnostic trip thresholds for a petrol five-gas and OBD-II tool covering model years 1990–2010 (valvetrain, EVAP, fuel-pressure, coolant-leak, misfire, and cam-timing faults). Emissions research papers do not state these service thresholds, so workshop manuals, OBD diagnostic documents, and analyser makers' application guides are the sources wanted.

1. What tailpipe CO2 concentration (% vol) do workshop or analyser sources report for VVT phaser lag at 2500 rpm (W0750) and an internal coolant leak (W0759), and what CO2 + O2 triangle sum (% vol) threshold indicates an exhaust air leak (W0789)?
2. What tailpipe O2 concentration (% vol) do workshop or analyser sources report for VVT phaser lag at 2500 rpm (W0751), an internal coolant leak (W0760), ignition misfire (W0782), rich misfire (W0788), and retarded cam timing on a MAF-metered engine at idle (W0811)?
3. What tailpipe HC concentration (ppm) or idle-to-2500-rpm change do workshop or analyser sources report for an EVAP purge valve stuck open (W0756) and an internal coolant leak (W0758)?
4. What tailpipe CO concentration (% vol) or idle-to-2500-rpm change do workshop or analyser sources report for an EVAP purge valve stuck open (W0757), rich misfire (W0787), a ruptured vacuum fuel-pressure regulator diaphragm (W0801), a GDI high-pressure fuel pump internal seal leak (W0803), and retarded cam timing on a MAP-metered engine at idle (W0807)?
5. What tailpipe NOx concentration (ppm) do workshop or analyser sources report when combustion is quenched by an internal coolant leak (W0761)?
6. What exhaust lambda value or idle-to-2500-rpm shift do workshop, OBD, or analyser sources report for normal operation (W0775), VVT phaser lag at 2500 rpm (W0752), an EVAP purge valve stuck open (W0754, W0755), an internal coolant leak (W0762), a worn engine (W0798), and a flat camshaft (W0799)?
7. What positive OBD-II MAF fuel-trim percentage (%) do workshop or OBD diagnostic sources report for retarded cam timing on a MAF-metered engine (W0814)?

Sources to try first: Bosch Automotive Handbook, OEM workshop manuals of 1990–2010 petrol cars, MOTOR or MOTOR Age five-gas diagnostic articles, ASE L1 study guide, analyser makers' application notes (Bosch, Snap-on, AVL, Sensors Inc.), and SAE J1979 or J1930.

## Claims

| claim_id | source file:line | quantity | value | unit | condition | class | why suspect |
|---|---|---|---|---|---|---|---|
| W0750 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:82 | CO2 | 14.0 | % vol | VVT phaser lag, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0751 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:82 | O2 | 0.3 | % vol | VVT phaser lag, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0752 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:82 | lambda | 1.005 | - | VVT phaser lag, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0754 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:88 | lambda idle to 2500 rpm | 1.00 → 0.92 | - | EVAP purge valve stuck open | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0755 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:88 | lambda change idle to 2500 rpm | Δλ ≈ −0.08 | - | EVAP purge valve stuck open | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0756 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:88 | HC idle to 2500 rpm | 40 → 250 | ppm | EVAP purge valve stuck open | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0757 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:88 | CO idle to 2500 rpm | 0.12 → 2.0 | % vol | EVAP purge valve stuck open | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0758 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:107 | HC | 200–400 | ppm | COOLANT_LEAK_INTERNAL | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0759 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:107 | CO2 | < 11.5 | % vol | COOLANT_LEAK_INTERNAL | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0760 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:107 | O2 (false lean) | > 2 | % vol | COOLANT_LEAK_INTERNAL | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0761 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:107 | NOx (quenched) | < 30 | ppm | COOLANT_LEAK_INTERNAL | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0762 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:107 | lambda (false lean) | > 1.05 | - | COOLANT_LEAK_INTERNAL | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0775 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:119 | lambda | 0.99–1.01 | - | NORMAL_OPERATION enum lookup | DIAGNOSTIC_THRESHOLD | the NORMAL_OPERATION gas vector gives λ 0.995–1.005 (W0407) |
| W0782 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:122 | O2 | > 3 | % vol | IGNITION_MISFIRE | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0787 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:124 | CO | > 1 | % vol | RICH_MISFIRE | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0788 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:124 | O2 | > 2 | % vol | RICH_MISFIRE | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0789 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:125 | triangle sum for air leak | > 16 OR < 14 | % vol | EXHAUST_AIR_LEAK | DIAGNOSTIC_THRESHOLD | as W0437: below 14 % the triangle gate halts as INVALID (W0283), so < 14 % cannot reach EXHAUST_AIR_LEAK |
| W0798 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:134 | lambda | ~1 | - | WORN_ENGINE | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0799 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:135 | lambda | ~1 | - | FLAT_CAMSHAFT | DIAGNOSTIC_THRESHOLD | the relation and summary for the same fault in wiki 06a give a false-lean λ with O2 1.5–3.0 % (W0665, W0678) |
| W0801 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:137 | CO | > 3 | % vol | VACUUM_REGULATOR_DIAPHRAGM_RUPTURE | DIAGNOSTIC_THRESHOLD | as W0565: wiki 06a relation gives CO 2.0–5.0 % (W0668) |
| W0803 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:138 | CO | > 3 | % vol | GDI_HPFP_INTERNAL_SEAL_LEAK | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0807 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:142 | CO | 3.5–7 | % vol | CAM_TIMING_RETARDED_MAP, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0811 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:143 | O2 | 2–4.5 | % vol | CAM_TIMING_RETARDED_MAF, idle | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0814 | wiki/06b_fault_atlas_valvetrain_egr_combustion.md:143 | MAF ECU positive fuel trims | +22…+42 | % | CAM_TIMING_RETARDED_MAF | DIAGNOSTIC_THRESHOLD | as W0724: beyond the ±25 % trim rail (W0347) |
