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

## Topic: OBDLab diagnostic thresholds and typical ranges

Row: T-AUD-278 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-AUD-278_<date>.<tool>.md.

These are literal values in the code of a petrol five-gas and OBD-II diagnostic tool (model years 1990-2010):
diagnostic thresholds, typical ranges, constants, and input bounds. The code names no primary source for them.
Workshop manuals, SAE J1979/J1930 or OBD documents, and analyser makers' guides are the sources wanted.

1. For 1990-2010 petrol engines, what engine coolant temperature (ECT) thresholds do OEM workshop manuals, SAE OBD documents, or diagnostic guides give for a warmed-up engine enabling diagnostic analytics, freezing volumetric efficiency and fuel-trim analytics due to cold coolant, expecting closed-loop fuel control, and flagging cold open-loop operation (`RK0001`, `RK0033`, `RK0034`, `RK0172`)?
2. For 1990-2010 petrol engines, what upper voltage bound defines the lean zone on a narrowband O2 sensor, what minimum and maximum lambda bounds represent plausible wideband O2 readings, and what steady-state deviation from stoichiometry indicates a biased wideband lambda offset (`RK0013`, `RK0020`, `RK0021`, `RK0023`, `RK0086`)?
3. In OBD-II plausibility checks on 1990-2010 petrol vehicles, what moving vehicle speed (VSS) cutoff and stalled engine speed (RPM) cutoff do diagnostic guides or SAE OBD references use to detect a stalled engine while the vehicle is moving (`RK0035`, `RK0036`)?
4. For 1990-2010 petrol engines, what volumetric efficiency (VE%) and manifold absolute pressure (MAP) thresholds indicate idle VE collapse, and what VE% and total fuel-trim thresholds together indicate mass airflow (MAF) sensor contamination (`RK0058`, `RK0059`, `RK0060`, `RK0061`)?
5. For 1990-2010 petrol engines, what throttle-position threshold defines wide-open throttle (WOT) for suppressing closed-loop analytics, and what calculated engine load bands (SAE J1979 PID $04) correspond to stabilized idle, regulatory high idle, and stress idle (`RK0002`, `RK0175`, `RK0177`, `RK0179`)?

Sources to try first: Bosch Automotive Handbook; SAE J1979 and SAE J1930; OEM workshop manuals for 1990-2010 petrol cars; ASE L1 study guide; analyser makers' application notes (Bosch, Snap-on, AVL); EPA and CARB I/M manuals.

## Claims

| claim_id | source file:line | quantity | value | unit | condition | class | why suspect |
|---|---|---|---|---|---|---|---|
| RK0001 | labs/obdlab/obdlab/core/analytics_preconditions.py:35 | coolant temperature warm threshold | 70 | °C | analytics preconditions minimum ECT | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §9 |
| RK0002 | labs/obdlab/obdlab/core/analytics_preconditions.py:38 | wide-open throttle threshold | 90 | % | throttle position >= 90% suppresses analytics | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §9 |
| RK0013 | labs/obdlab/obdlab/core/o2_normalizer.py:31 | narrowband O2 lean zone upper voltage | 0.40 | V | upper bound of LEAN_STATE | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §11.1 |
| RK0020 | labs/obdlab/obdlab/core/o2_normalizer.py:42 | minimum plausible wideband lambda | 0.7 | - | valid lambda clamp minimum | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §5 |
| RK0021 | labs/obdlab/obdlab/core/o2_normalizer.py:43 | maximum plausible wideband lambda | 1.3 | - | valid lambda clamp maximum | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §5 |
| RK0023 | labs/obdlab/obdlab/core/o2_normalizer.py:50 | wideband lambda biased-offset threshold | 0.05 | - | steady-state /lambda - 1.0/ > 0.05 | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: o2-logic/03 §BIASED_OFFSET; o2-logic/08 |
| RK0033 | labs/obdlab/obdlab/core/semantic_consistency_checker.py:21 | thermal gate cold coolant cutoff | 75 | °C | ECT < 75°C freezes VE/trim analytics | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §4.1 |
| RK0034 | labs/obdlab/obdlab/core/semantic_consistency_checker.py:22 | closed-loop expected coolant threshold | 80 | °C | Physics_Gate_2 closed-loop ECT >= 80°C | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §4 |
| RK0035 | labs/obdlab/obdlab/core/semantic_consistency_checker.py:23 | moving vehicle speed cutoff | 10 | km/h | Physics_Gate_1 VSS > 10 km/h while RPM < 400 | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §4 |
| RK0036 | labs/obdlab/obdlab/core/semantic_consistency_checker.py:24 | stalled engine RPM cutoff | 400 | rpm | Physics_Gate_1 RPM < 400 while VSS > 10 | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §4 |
| RK0058 | labs/obdlab/obdlab/core/ve_engine.py:46 | idle VE collapse cutoff | 50.0 | % | VE% < 50% triggers FAULT_VE_IDLE_COLLAPSE | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §6.4; §10.3 |
| RK0059 | labs/obdlab/obdlab/core/ve_engine.py:47 | idle VE collapse MAP floor | 45.0 | kPa | MAP > 45 kPa required for collapse trigger | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: BP §2 |
| RK0060 | labs/obdlab/obdlab/core/ve_engine.py:48 | MAF contamination VE cutoff | 65.0 | % | VE% < 65% triggers FAULT_MAF_CONTAMINATION | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §6.4; §10.3 |
| RK0061 | labs/obdlab/obdlab/core/ve_engine.py:49 | MAF contamination trim cutoff | 15.0 | % | total fuel trim > +15% with VE < 65% | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §6.4; §10.3 |
| RK0086 | labs/obdlab/obdlab/schemas/payload.py:75 | normalized_obd_lambda valid range | 0.7 - 1.3 | - | schema bounds | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §5 |
| RK0172 | labs/obdlab/obdlab/config/obd_translation_rules.yaml:9 | COLD_OPEN_LOOP_INVALID ECT ceiling | 75.0 | °C | coolant_temp_c < 75.0 | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §8.2 |
| RK0175 | labs/obdlab/obdlab/config/obd_translation_rules.yaml:21 | STABILIZED_IDLE load ceiling | 30.0 | % | calculated_engine_load_pct < 30.0 | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §8.2 |
| RK0177 | labs/obdlab/obdlab/config/obd_translation_rules.yaml:35 | REGULATORY_HIGH_IDLE load band | 15.0 - 40.0 | % | calculated_engine_load_pct band | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §8.2 |
| RK0179 | labs/obdlab/obdlab/config/obd_translation_rules.yaml:47 | STRESS_IDLE load band | 10.0 - 60.0 | % | calculated_engine_load_pct band | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §8.2 |
