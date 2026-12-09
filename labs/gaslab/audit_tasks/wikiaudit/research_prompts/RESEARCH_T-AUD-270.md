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

## Topic: COMLab code thresholds (delta engine, perception and power-loss checks), part 2 of 2

Row: T-AUD-270 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-AUD-270_<date>.<tool>.md.

These claims are literal values in the code of a petrol five-gas and OBD-II diagnostic tool (model years 1990-2010): thresholds, typical ranges, constants or input bounds. The code names no primary source for them. Workshop manuals, SAE J1979/J1930 or OBD documents, and analyser makers' guides are the sources wanted.

1. What engine power-loss percentage defines a warning/degraded-performance band, and what exhaust O2 (% vol) and lambda floors distinguish ignition-pathway from lean-pathway misfires in petrol diagnostics? (CK0028, CK0029, CK0030)
2. What stoichiometric lambda window and sensor-vs-exhaust plausibility (truth-filter) lambda bounds do petrol five-gas and OBD-II references use for narrowband-O2-to-lambda mapping and compensated-rich (leaking-injector) detection? (CK0047, CK0139, CK0140, CK0141, CK0142)
3. What Brettschneider exhaust-gas lambda threshold defines a classic lean condition in petrol five-gas analysis, and what OBD-reported lambda threshold indicates an overwhelmed catalytic converter? (CK0365, CK0440)
4. What engine coolant temperature (ECT) thresholds do petrol OEM workshop manuals and OBD-II references specify for a fully warmed engine and for an overheating condition? (CK0129, CK0592)
5. What low and high control-module/battery voltage boundaries do petrol OEM workshop manuals or OBD-II diagnostic guides specify while the engine is running? (CK0136, CK0137)
6. What negative fuel-trim percentage threshold indicates a railed rich-compensation condition (ECU pulling fuel for a leaking injector) in petrol OBD-II diagnostics? (CK0143)
7. What downstream narrowband O2 sensor voltage threshold indicates a lean/excess-oxygen reading consistent with an exhaust air leak in petrol OBD-II diagnostics? (CK0403)
8. What manifold absolute pressure (MAP, in kPa) range or threshold at idle do petrol workshop manuals and five-gas/vacuum diagnostic guides associate with low compression or mechanical wear? (CK0469)

Sources to try first: Bosch Automotive Handbook, OEM workshop manuals of 1990-2010 petrol cars, SAE J1979 and SAE J1930, MOTOR or MOTOR Age five-gas diagnostic articles, the ASE L1 study guide, and analyser makers' application notes (Bosch, Snap-on, AVL, Sensors Inc.).

## Claims

| claim_id | source file:line | quantity | value | unit | condition | class | why suspect |
|---|---|---|---|---|---|---|---|
| CK0028 | labs/comlab/comlab/analytics/power_loss_analytics.py:39 | power loss WARNING band | ≥ 10.0 | % | severity mapping | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: lld: §7 — >= 10% → WARNING_DEGRADED_PERFORMANCE |
| CK0029 | labs/comlab/comlab/analytics/power_loss_analytics.py:42 | ignition pathway O2 floor | > 2.0 | % vol | misfire power-loss pathway | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: lld: §7 — O2% must exceed this for ignition pathway |
| CK0030 | labs/comlab/comlab/analytics/power_loss_analytics.py:43 | lean pathway lambda floor | > 1.05 | - | misfire power-loss pathway | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: lld: §7 — lambda must exceed this for lean pathway |
| CK0047 | labs/comlab/comlab/analytics/power_loss_analytics.py:64 | rich lambda outside stoich window | 0.950 | - | narrowband voltage → lambda mapping | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: wiki: OBD_VOCABULARY §12.1 — rich outside stoich |
| CK0129 | labs/comlab/comlab/core/lab_pipeline_aggregator.py:74 | engine-warmed remediation gate ECT | 75 | °C | remediation message | DIAGNOSTIC_THRESHOLD | 02_lab_input_contract.md §2 states no temperature (engine_warmed is a bool); OBDLab_KG_Wiki.md §9 warm gate is coolant_temp_c ≥ 70 and integration_shim _FF_WARM_ECT_C is 70.0 (CK0236); T-AUD-23c: covered by T-AUD-17 (cold cutoff 70 vs 75); the code cites: wiki: 02_lab_input_contract.md §2 — warmed gate |
| CK0136 | labs/comlab/comlab/core/perception_contradiction.py:47 | control-module rail low boundary | < 12.0 | V | engine running | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: wiki: 02_lab_input_contract.md §2a — low rail boundary |
| CK0137 | labs/comlab/comlab/core/perception_contradiction.py:48 | control-module rail high boundary | > 15.0 | V | engine running | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: wiki: 02_lab_input_contract.md §2a — high rail boundary |
| CK0139 | labs/comlab/comlab/core/perception_contradiction.py:50 | lambda truth filter low | 0.90 | - | perception vs truth | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: wiki: Sensor_Fault_Family.md §Lambda Truth filter |
| CK0140 | labs/comlab/comlab/core/perception_contradiction.py:51 | lambda truth filter high | 1.10 | - | perception vs truth | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: wiki: Sensor_Fault_Family.md §Lambda Truth filter |
| CK0141 | labs/comlab/comlab/core/perception_contradiction.py:52 | compensated-rich stoich window low | 0.95 | - | lambda_chem, leaking injector | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: wiki: ERR-RM-003_Leaking_Fuel_Injector.md |
| CK0142 | labs/comlab/comlab/core/perception_contradiction.py:53 | compensated-rich stoich window high | 1.05 | - | lambda_chem, leaking injector | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: wiki: ERR-RM-003_Leaking_Fuel_Injector.md |
| CK0143 | labs/comlab/comlab/core/perception_contradiction.py:54 | compensated-rich railed trim | ≤ -15.0 | % | leaking injector, ECU pulling fuel | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: wiki: ERR-RM-003_Leaking_Fuel_Injector.md line 49 |
| CK0365 | labs/comlab/registry/rules/catalyst_failure.json:282 | obd_lambda | ≤ 0.1 | - | CF-006 CATALYST_OVERWHELMED, SUGGESTIVE | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBD_VOCABULARY §3 |
| CK0403 | labs/comlab/registry/rules/exhaust_leak.json:65 | o2_downstream | < 0.45 | V | EL-002 EXHAUST_AIR_LEAK, SUGGESTIVE | DIAGNOSTIC_THRESHOLD | RESOLVED T-COMA-32 (was ≥ 0.45, the rich side; now lt 0.45 = lean, OBD_VOCABULARY §12.1); the description says the downstream O2 reads lean (excess oxygen); a narrowband reading ≥ 0.45 V is the rich side of the ~0.45 V stoichiometric centre (OBD_VOCABULARY §12.1); the code cites: OBD_VOCABULARY §6 |
| CK0440 | labs/comlab/registry/rules/lean_condition.json:8 | lambda_chem (Brettschneider) | > 1.05 | - | LC-001 classic lean condition | DIAGNOSTIC_THRESHOLD | the wiki gives LEAN_MIXTURE as λ > 1.05 (W0416); 1.03 – 1.07 is the vocabulary's BORDERLINE_LEAN band (W1242); T-AUD-23c: fix row T-AUD-24i; RESOLVED T-AUD-24i; RESOLVED re-valued T-AUD-242: line now > 1.05; the code cites: GAS_VOCABULARY §3 |
| CK0469 | labs/comlab/registry/rules/mechanical_wear.json:133 | map_kpa | < 30.0 | kPa | MW-004 WORN_ENGINE, SUGGESTIVE (idle) | DIAGNOSTIC_THRESHOLD | RESOLVED T-COMA-32 (map_kpa < 30.0 row removed; weak-vacuum MAP floor unverified); low compression gives weak manifold vacuum, that is a higher absolute MAP; a MAP below 30 kPa is strong vacuum; the code cites: GAS_VOCABULARY §3 |
| CK0592 | labs/comlab/registry/rules/overheating.json:14 | ect_c | ≥ 108.0 | °C | OV-001, DEFINITIVE | DIAGNOSTIC_THRESHOLD | OBD_VOCABULARY §23.1 sets OVERHEATING_THRESHOLD at ≥ 108 °C and the rule description says 'above the OVERHEATING_THRESHOLD'; the rule gates at > 110; T-AUD-23c: fix row T-AUD-24i; RESOLVED T-AUD-24i; the code cites: OBD_VOCABULARY §23.1 |
