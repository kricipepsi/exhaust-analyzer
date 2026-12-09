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

## Topic: typical gas values of the COMLab case library (`entries.yaml`), part 1 of 4

Row: T-AUD-271 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-AUD-271_<date>.<tool>.md.
These are literal values in the code of a petrol five-gas and OBD-II diagnostic tool (model years 1990-2010): thresholds, typical ranges, constants or input bounds. The code names no primary source for them (or cites only internal design notes or secondary summaries). Workshop manuals, SAE J1979/J1930 or OBD documents, analyser makers' guides, and published industry repair-frequency or emissions-baseline reports are the sources wanted.

1. What typical engine-out (pre-catalyst) CO concentration does a published petrol-engine or five-gas source state when pre-cat lambda is <= 1.000 versus > 1.000, and what typical engine-out HC concentration (ppm) is used as a petrol baseline for catalyst health assessment (CK0039, CK0040, CK0041)?
2. For petrol vehicles presenting with rough idle or shudder, what verified case frequencies or repair shares does RepairPal (or an equivalent published automotive repair database) report for vacuum leaks / unmetered air, spark plug degradation, and ignition coil failure (CK1436, CK1437, CK1438)?
3. What national check-engine-light (MIL) repair shares does the CarMD Vehicle Health Index report for catalytic converters, oxygen sensors, ignition coil and spark plug sets, mass airflow (MAF) sensors, and EVAP purge valves on petrol vehicles (CK1440, CK1441, CK1442, CK1443, CK1444)?
4. What certified warm-engine baseline tailpipe emissions (HC, CO, and NOx in g/km) and fuel consumption (in L/100km) do published petrol-vehicle test datasets or OEM/regulatory baseline studies report for 1990-2010 petrol passenger cars (CK1480, CK1481, CK1482, CK1483)?
5. During ignition coil or secondary-insulation breakdown on a petrol engine, what change in tailpipe HC, pre-TWC HC level, CO, NOx, and fuel consumption do five-gas diagnostic guides or emissions studies state relative to a healthy baseline (CK1485, CK1486, CK1487, CK1488, CK1489)?
6. During a vacuum leak or unmetered air ingress fault on a petrol engine, what change in HC concentration (in ppm) do five-gas diagnostic guides or emissions studies state relative to baseline (CK1490)?

Sources to try first: Bosch Automotive Handbook, OEM workshop manuals of 1990-2010 petrol cars, MOTOR or MOTOR Age five-gas diagnostic articles, analyser makers' application notes (Bosch, Snap-on, AVL, Sensors Inc.), SAE J1979 or J1930, CarMD Vehicle Health Index reports, and RepairPal common-problem statistics.

## Claims

| claim_id | source file:line | quantity | value | unit | condition | class | why suspect |
|---|---|---|---|---|---|---|---|
| CK0039 | labs/comlab/comlab/analytics/power_loss_analytics.py:56 | engine-out CO baseline | 0.65 | % vol | pre-cat lambda ≤ 1.000 | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22); the code cites: lld: §7 — engine-out CO baseline when pre-cat lambda ≤ 1.000 |
| CK0040 | labs/comlab/comlab/analytics/power_loss_analytics.py:57 | engine-out CO baseline | 0.15 | % vol | pre-cat lambda > 1.000 | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22); the code cites: lld: §7 — engine-out CO baseline when pre-cat lambda > 1.000 |
| CK0041 | labs/comlab/comlab/analytics/power_loss_analytics.py:58 | engine-out HC baseline | 250.0 | ppm | catalyst health index | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22); the code cites: lld: §7 — engine-out HC baseline (PPM) |
| CK1436 | labs/comlab/comlab/config/proposals/entries.yaml:333 | verified case frequency | 64 | % | rough_idle_shudder, Vacuum Leak / Unmetered Air (RepairPal) | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1437 | labs/comlab/comlab/config/proposals/entries.yaml:335 | verified case frequency | 21 | % | rough_idle_shudder, Spark Plug degradation (RepairPal) | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1438 | labs/comlab/comlab/config/proposals/entries.yaml:337 | verified case frequency | 15 | % | rough_idle_shudder, Ignition Coil failure (RepairPal) | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1440 | labs/comlab/comlab/config/proposals/entries.yaml:344 | national check-engine-light repair share | 6.26 | % | CarMD Vehicle Health Index, Catalytic converter | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1441 | labs/comlab/comlab/config/proposals/entries.yaml:346 | national check-engine-light repair share | 6.16 | % | CarMD Vehicle Health Index, Oxygen sensor | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1442 | labs/comlab/comlab/config/proposals/entries.yaml:348 | national check-engine-light repair share | 5.23 | % | CarMD Vehicle Health Index, Ignition coil + spark plug set | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1443 | labs/comlab/comlab/config/proposals/entries.yaml:350 | national check-engine-light repair share | 5.01 | % | CarMD Vehicle Health Index, Mass airflow (MAF) sensor | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1444 | labs/comlab/comlab/config/proposals/entries.yaml:352 | national check-engine-light repair share | 4.43 | % | CarMD Vehicle Health Index, EVAP purge valve | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1480 | labs/comlab/comlab/config/proposals/entries.yaml:438 | certified warm-engine baseline HC | ~0.15 | g/km | COMLab-G warm-engine baseline (AnswerSymLab.md) | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1481 | labs/comlab/comlab/config/proposals/entries.yaml:438 | certified warm-engine baseline CO | 0.61 | g/km | COMLab-G warm-engine baseline (AnswerSymLab.md) | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1482 | labs/comlab/comlab/config/proposals/entries.yaml:438 | certified warm-engine baseline NOx | 0.26 | g/km | COMLab-G warm-engine baseline (AnswerSymLab.md) | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1483 | labs/comlab/comlab/config/proposals/entries.yaml:438 | certified warm-engine baseline fuel consumption | 11.01 | L/100km | COMLab-G warm-engine baseline (AnswerSymLab.md) | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1485 | labs/comlab/comlab/config/proposals/entries.yaml:441 | HC delta | 0 | % | Ignition coil / secondary-insulation breakdown, tailpipe | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1486 | labs/comlab/comlab/config/proposals/entries.yaml:441 | HC level | > 1000 | ppm | Ignition coil / secondary-insulation breakdown, pre-TWC | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1487 | labs/comlab/comlab/config/proposals/entries.yaml:442 | CO delta | +60 | % | Ignition coil / secondary-insulation breakdown | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1488 | labs/comlab/comlab/config/proposals/entries.yaml:443 | NOx delta | -40 | % | Ignition coil / secondary-insulation breakdown | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1489 | labs/comlab/comlab/config/proposals/entries.yaml:444 | fuel consumption delta | +6 | % | Ignition coil / secondary-insulation breakdown | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1490 | labs/comlab/comlab/config/proposals/entries.yaml:447 | HC delta | +150 | ppm | Vacuum leak / unmetered air ingress | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
