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

## Topic: COMLab code thresholds (delta engine, perception and power-loss checks), part 1 of 2

Row: T-AUD-269 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-AUD-269_<date>.<tool>.md.
These values are literal numbers in the code of a petrol five-gas and OBD-II diagnostic tool (model years 1990-2010): thresholds, typical ranges, constants, or input bounds. The code names no primary source for them. Workshop manuals, SAE J1979/J1930 or OBD documents, and exhaust-gas analyser makers' guides are the primary and trade sources wanted.

1. For petrol engines in MAF closed-loop operation transitioning from low idle to elevated/stress idle, what change in total fuel trim (`ΔTrim`, %) do workshop or OBD-II diagnostic sources report for a vacuum leak, fuel starvation or MAF under-reporting, and exhaust backpressure (CK0002, CK0003, CK0004)?
2. At low idle and at elevated/stress idle on 1990-2010 petrol cars, what total fuel trim (%) values or bands do diagnostic guides give to distinguish a vacuum leak, fuel starvation, MAF under-reporting, and exhaust backpressure (CK0005, CK0006, CK0007, CK0008, CK0009)?
3. On forced-induction (turbocharged) petrol engines operating under boost, what short-term fuel trim (STFT, %) shift or threshold do OEM or trade diagnostic sources associate with a post-turbo boost or charge-air leak (CK0015)?
4. Between low idle and 2500 rpm on a petrol engine, what change in tailpipe hydrocarbon concentration (`ΔHC`, ppm) do five-gas diagnostic guides state for worn piston rings versus worn valve stem seals (CK0010, CK0011)?
5. At 2500 rpm on a petrol engine with a flat camshaft lobe or mechanical breathing misfire, what elevated tailpipe O2 concentration (% vol) do five-gas diagnostic sources report (CK0012)?
6. Between low idle and 2500 rpm on a petrol engine, what change in tailpipe NOx (`ΔNOx`, ppm) indicates a stuck-closed EGR valve, and what change in lambda (`Δλ`) indicates rich-fault attenuation (CK0013, CK0014)?
7. For petrol five-gas exhaust sample validity, what lower and upper bounds (% vol) do analyser makers' manuals or I/M standards give for the total gas sum (`vsum`), and what `CO + CO2` (% vol) threshold indicates sample dilution failure (CK0016, CK0017, CK0018)?
8. In petrol-engine diagnostic or chassis-dynamometer power-loss checks, what percentage power-loss threshold (%) do OEM or workshop sources treat as a critical severity band requiring immediate attention (CK0027)?

Sources to try first: Bosch Automotive Handbook; OEM workshop manuals of 1990-2010 petrol cars; MOTOR and MOTOR Age five-gas diagnostic articles; ASE L1 Advanced Engine Performance study guide; analyser makers' application notes (Bosch, Snap-on, AVL, Sensors Inc.); SAE J1979 and J1930; EPA and CARB I/M manuals.

## Claims

| claim_id | source file:line | quantity | value | unit | condition | class | why suspect |
|---|---|---|---|---|---|---|---|
| CK0002 | labs/comlab/comlab/analytics/delta_engine.py:165 | vacuum leak ΔTrim | ≤ -10.0 | % | low idle → stress idle, MAF closed-loop | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: wiki: delta-relations/02 — vacuum leak ΔTrim ≤ -10 |
| CK0003 | labs/comlab/comlab/analytics/delta_engine.py:166 | fuel starvation / MAF under-report ΔTrim | ≥ +10.0 | % | low idle → stress idle | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: wiki: delta-relations/03,04 — starvation/MAF ΔTrim ≥ +10 |
| CK0004 | labs/comlab/comlab/analytics/delta_engine.py:167 | exhaust backpressure ΔTrim | ≤ -10.0 | % | low idle → stress idle | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: wiki: delta-relations/05 — backpressure ΔTrim ≤ -10 |
| CK0005 | labs/comlab/comlab/analytics/delta_engine.py:168 | vacuum leak total trim | ≥ +15.0 | % | low idle | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: wiki: delta-relations/02 — vacuum leak low-idle +15..+25 |
| CK0006 | labs/comlab/comlab/analytics/delta_engine.py:169 | fuel starvation total trim | ≤ +5.0 | % | low idle | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: wiki: delta-relations/03 — fuel starvation low-idle 0..+5 |
| CK0007 | labs/comlab/comlab/analytics/delta_engine.py:170 | MAF under-report total trim | ≤ +8.0 | % | low idle | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: wiki: delta-relations/04 — MAF under-report low-idle 0..+8 |
| CK0008 | labs/comlab/comlab/analytics/delta_engine.py:171 | exhaust backpressure total trim | ≤ -12.0 | % | stress idle | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: wiki: delta-relations/05 — backpressure elevated ≤ -12 |
| CK0009 | labs/comlab/comlab/analytics/delta_engine.py:172 | exhaust backpressure total trim (≈ 0 band) | /trim/ ≤ 5.0 | % | low idle | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: wiki: delta-relations/05 — backpressure starts ≈ 0 at low idle |
| CK0010 | labs/comlab/comlab/analytics/delta_engine.py:175 | worn rings ΔHC | ≥ +100 | ppm | low idle → 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: wiki: delta-relations/07 — worn rings ΔHC ≥ +100 (15→180) |
| CK0011 | labs/comlab/comlab/analytics/delta_engine.py:176 | worn valve seals ΔHC | ≤ -50 | ppm | low idle → 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: wiki: delta-relations/07 — worn valve seals ΔHC ≤ -50 (120→15) |
| CK0012 | labs/comlab/comlab/analytics/delta_engine.py:177 | flat cam elevated O2 | ≥ 2.5 | % vol | 2500 rpm, flat camshaft lobe | DIAGNOSTIC_THRESHOLD | code 2.0 but its own comment says O2 ≥ ~2.5 and Vault/labs/obdlab/wiki/delta-relations/07 row GAS-FC-001 gives O2 2.50 at 2500 rpm; T-AUD-23c: fix row T-AUD-24i; RESOLVED T-AUD-24i; the code cites: wiki: delta-relations/07 — flat cam breathing misfire, elevated O2 ≥ ~2.5 |
| CK0013 | labs/comlab/comlab/analytics/delta_engine.py:178 | EGR stuck closed ΔNOx | ≥ +800 | ppm | low idle → 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: wiki: delta-relations/07 — EGR stuck-closed ΔNOx ≥ +800 (1500→2800) |
| CK0014 | labs/comlab/comlab/analytics/delta_engine.py:179 | rich-fault attenuation Δλ | ≥ +0.05 | - | low idle → 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: wiki: delta-relations/07 — rich faults attenuate, Δλ ≥ +0.05 |
| CK0015 | labs/comlab/comlab/analytics/delta_engine.py:182 | post-turbo boost leak STFT | ≈ -20.0 | % | forced induction, under boost | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: wiki: delta-relations/06 — post-turbo leak ≈ -20 % STFT |
| CK0016 | labs/comlab/comlab/analytics/delta_engine.py:185 | vsum valid sample lower edge | ≥ 14.0 | % vol | 5-gas sample validity | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: wiki: delta-relations/08 — valid sample vsum ≥ 14 |
| CK0017 | labs/comlab/comlab/analytics/delta_engine.py:186 | vsum valid sample upper edge | ≤ 18.0 | % vol | 5-gas sample validity | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: wiki: delta-relations/08 — valid sample vsum ≤ 18 |
| CK0018 | labs/comlab/comlab/analytics/delta_engine.py:187 | dilution fail CO+CO2 | ≤ 6.0 | % vol | 5-gas sample validity | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: wiki: delta-relations/08 — dilution fail if CO+CO2 ≤ 6 |
| CK0027 | labs/comlab/comlab/analytics/power_loss_analytics.py:38 | power loss CRITICAL band | ≥ 20.0 | % | severity mapping | DIAGNOSTIC_THRESHOLD | not checked yet: code literal with no primary source (T-AUD-22); the code cites: lld: §7 — >= 20% → CRITICAL_IMMEDIATE_STOP |
