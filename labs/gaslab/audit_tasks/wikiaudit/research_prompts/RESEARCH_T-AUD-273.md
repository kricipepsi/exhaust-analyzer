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

## Topic: typical gas values of the COMLab case library (`entries.yaml`), part 3 of 4

Row: T-AUD-273 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-AUD-273_<date>.<tool>.md.
These values are literal numbers in the code of a petrol five-gas and OBD-II diagnostic tool (model years 1990-2010): thresholds, typical ranges, constants or input bounds. The code names no primary source for them. Workshop manuals, SAE J1979/J1930 or OBD documents, and analyser makers' guides are the sources wanted.

1. What change in tailpipe HC (in ppm or percent, including over an FTP drive cycle where noted) do published sources report for a petrol engine with head gasket coolant leakage (CK1513), a leaking or stuck-open fuel injector (CK1516), a cold-biased coolant temperature sensor over FTP (CK1520), a throttle body butterfly fault (CK1526), or a throttle body idle-control valve fault (CK1530)?
2. What change in tailpipe CO (percent change) or tailpipe CO concentration (percent volume) do published sources report for a petrol engine with head gasket coolant leakage (CK1514), a leaking or stuck-open fuel injector (CK1517), a cold-biased coolant temperature sensor over FTP (CK1521) or at the tailpipe (CK1522), a throttle body butterfly fault (CK1527), or a throttle body idle-control valve fault (CK1531)?
3. What percentage change in tailpipe NOx do published sources report for a petrol engine with oil burning from worn valve-stem seals or piston rings (CK1512), head gasket coolant leakage (CK1515), a leaking or stuck-open fuel injector (CK1518), a cold-biased coolant temperature sensor over FTP (CK1523), a throttle body butterfly fault (CK1528), or a throttle body idle-control valve fault (CK1532)?
4. What tailpipe lambda value do published sources report for a petrol engine with a cold-biased coolant temperature sensor fault causing an extremely rich mixture (CK1524)?
5. What percentage change in fuel consumption do published sources report for a petrol engine with a leaking or stuck-open fuel injector (CK1519), a throttle body butterfly fault (CK1529), or a throttle body idle-control valve fault (CK1533)?

Sources to try first: Bosch Automotive Handbook, OEM workshop manuals of 1990-2010 petrol cars, MOTOR or MOTOR Age five-gas articles, ASE L1 study guide, analyser makers' application notes (Bosch, Snap-on, AVL, Sensors Inc.), SAE J1979 or J1930, EPA or CARB I/M manuals, and peer-reviewed petrol-engine emissions fault-simulation papers.

## Claims

| claim_id | source file:line | quantity | value | unit | condition | class | why suspect |
|---|---|---|---|---|---|---|---|
| CK1512 | labs/comlab/comlab/config/proposals/entries.yaml:479 | NOx delta | -20 | % | Valve-stem seals / piston rings (oil burning) | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1513 | labs/comlab/comlab/config/proposals/entries.yaml:484 | HC delta | +150 | ppm | Head gasket failure (coolant leakage) | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1514 | labs/comlab/comlab/config/proposals/entries.yaml:485 | CO delta | -0.2 | % | Head gasket failure (coolant leakage) | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1515 | labs/comlab/comlab/config/proposals/entries.yaml:486 | NOx delta | -50 | % | Head gasket failure (coolant leakage) | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1516 | labs/comlab/comlab/config/proposals/entries.yaml:491 | HC delta | +49 | % | Leaking / stuck-open fuel injector | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1517 | labs/comlab/comlab/config/proposals/entries.yaml:492 | CO delta | -5 | % | Leaking / stuck-open fuel injector | TYPICAL_RANGE | leaking/stuck-open fuel injector causes rich fueling which normally increases tailpipe CO rather than decreasing it by -5%; NOT LIVE (T-AUD-23c): config/proposals/entries.yaml is loaded by no code |
| CK1518 | labs/comlab/comlab/config/proposals/entries.yaml:493 | NOx delta | +352 | % | Leaking / stuck-open fuel injector | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1519 | labs/comlab/comlab/config/proposals/entries.yaml:494 | fuel consumption delta | +15 to +30 | % | Leaking / stuck-open fuel injector | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1520 | labs/comlab/comlab/config/proposals/entries.yaml:497 | HC delta | +1284.6 | % | Coolant-temperature-sensor (CTS) bias cold, FTP | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1521 | labs/comlab/comlab/config/proposals/entries.yaml:498 | CO delta | +3175 | % | Coolant-temperature-sensor (CTS) bias cold, FTP | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1522 | labs/comlab/comlab/config/proposals/entries.yaml:498 | CO level | 8.49 | % | Coolant-temperature-sensor (CTS) bias cold, tailpipe | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1523 | labs/comlab/comlab/config/proposals/entries.yaml:499 | NOx delta | +201.2 | % | Coolant-temperature-sensor (CTS) bias cold, FTP | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1524 | labs/comlab/comlab/config/proposals/entries.yaml:500 | lambda level | 0.77 | - | Coolant-temperature-sensor (CTS) bias cold, extremely rich | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1526 | labs/comlab/comlab/config/proposals/entries.yaml:504 | HC delta | +31 | % | Throttle body butterfly fault | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1527 | labs/comlab/comlab/config/proposals/entries.yaml:505 | CO delta | +218 | % | Throttle body butterfly fault | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1528 | labs/comlab/comlab/config/proposals/entries.yaml:506 | NOx delta | -40 | % | Throttle body butterfly fault | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1529 | labs/comlab/comlab/config/proposals/entries.yaml:507 | fuel consumption delta | +16 | % | Throttle body butterfly fault | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1530 | labs/comlab/comlab/config/proposals/entries.yaml:510 | HC delta | -28 | % | Throttle body idle-control valve | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1531 | labs/comlab/comlab/config/proposals/entries.yaml:511 | CO delta | -51 | % | Throttle body idle-control valve | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1532 | labs/comlab/comlab/config/proposals/entries.yaml:512 | NOx delta | +151 | % | Throttle body idle-control valve | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1533 | labs/comlab/comlab/config/proposals/entries.yaml:513 | fuel consumption delta | +11 | % | Throttle body idle-control valve | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
