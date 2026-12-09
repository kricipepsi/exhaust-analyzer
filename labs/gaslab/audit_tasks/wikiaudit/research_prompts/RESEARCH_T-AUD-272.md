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

## Topic: typical gas values of the COMLab case library (`entries.yaml`), part 2 of 4

Row: T-AUD-272 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-AUD-272_<date>.<tool>.md.
These are literal values in the code of a petrol five-gas and OBD-II diagnostic tool (model years 1990-2010): thresholds, typical ranges, constants or input bounds. The code names no primary source for them. Workshop manuals, SAE J1979/J1930 or OBD documents and analyser makers' guides are the sources wanted.

1. What change in tailpipe CO concentration (in % or relative %) do workshop or analyser sources report for a petrol engine under vacuum leak / unmetered air ingress (CK1491), catalytic converter melting or degradation at cruise (CK1495), MAF sensor contamination (CK1499), EVAP purge valve stuck open (CK1503), crankshaft/camshaft position sensor dropout causing stall (CK1508), and oil burning from worn valve-stem seals or piston rings (CK1511)?
2. What change in tailpipe HC concentration (in ppm or relative %) do sources report for a petrol engine under catalytic converter melting or degradation at cruise (CK1494), MAF sensor contamination (CK1498), EVAP purge valve stuck open (CK1502), crankshaft/camshaft position sensor dropout causing stall (CK1507), and oil burning from worn valve-stem seals or piston rings (CK1510)?
3. What change in NOx concentration (in ppm or relative %) do sources report for a petrol engine under vacuum leak / unmetered air ingress engine-out (CK1492), catalytic converter melting or degradation at cruise (CK1496), MAF sensor contamination (CK1500), EVAP purge valve stuck open (CK1504), and crankshaft/camshaft position sensor dropout causing stall (CK1509)?
4. What lambda value or lean threshold do diagnostic and workshop sources give for a petrol engine with a vacuum leak / unmetered air ingress (CK1493)?
5. What short-term fuel trim (STFT) percentage threshold or typical range do OBD-II diagnostic sources report for a petrol engine with an EVAP purge valve stuck open (CK1505)?
6. What percentage change in petrol fuel consumption do workshop or engineering sources report for catalytic converter melting or degradation at cruise (CK1497), MAF sensor contamination (CK1501), and an EVAP purge valve stuck open (CK1506)?

Sources to try first: Bosch Automotive Handbook (petrol emissions and three-way catalyst sections), OEM workshop manuals for 1990-2010 petrol cars, MOTOR and MOTOR Age five-gas diagnostic articles, ASE L1 study guide, analyser makers' application notes (Bosch, Snap-on, AVL, Sensors Inc.), and SAE J1979 / J1930 OBD-II documents.

## Claims

| claim_id | source file:line | quantity | value | unit | condition | class | why suspect |
|---|---|---|---|---|---|---|---|
| CK1491 | labs/comlab/comlab/config/proposals/entries.yaml:448 | CO delta | -0.3 | % | Vacuum leak / unmetered air ingress | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1492 | labs/comlab/comlab/config/proposals/entries.yaml:449 | NOx delta | >+1500 | ppm | Vacuum leak / unmetered air ingress, engine-out | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1493 | labs/comlab/comlab/config/proposals/entries.yaml:450 | lambda level | > 1.05 | - | Vacuum leak / unmetered air ingress, lean | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1494 | labs/comlab/comlab/config/proposals/entries.yaml:453 | HC delta | +297 | % | Catalytic converter melting / degradation (cruise) | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1495 | labs/comlab/comlab/config/proposals/entries.yaml:454 | CO delta | +211 | % | Catalytic converter melting / degradation (cruise) | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1496 | labs/comlab/comlab/config/proposals/entries.yaml:455 | NOx delta | +378 | % | Catalytic converter melting / degradation (cruise) | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1497 | labs/comlab/comlab/config/proposals/entries.yaml:456 | fuel consumption delta | +7 | % | Catalytic converter melting / degradation (cruise) | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1498 | labs/comlab/comlab/config/proposals/entries.yaml:459 | HC delta | +168 | % | Mass-airflow (MAF) sensor contamination | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1499 | labs/comlab/comlab/config/proposals/entries.yaml:460 | CO delta | +782 | % | Mass-airflow (MAF) sensor contamination | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1500 | labs/comlab/comlab/config/proposals/entries.yaml:461 | NOx delta | -86 | % | Mass-airflow (MAF) sensor contamination | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1501 | labs/comlab/comlab/config/proposals/entries.yaml:462 | fuel consumption delta | +3 | % | Mass-airflow (MAF) sensor contamination | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1502 | labs/comlab/comlab/config/proposals/entries.yaml:465 | HC delta | +200 | ppm | EVAP purge valve stuck open | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1503 | labs/comlab/comlab/config/proposals/entries.yaml:466 | CO delta | +1.5 | % | EVAP purge valve stuck open | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1504 | labs/comlab/comlab/config/proposals/entries.yaml:467 | NOx delta | -15 | % | EVAP purge valve stuck open | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1505 | labs/comlab/comlab/config/proposals/entries.yaml:468 | STFT level | < -10 | % | EVAP purge valve stuck open | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1506 | labs/comlab/comlab/config/proposals/entries.yaml:468 | fuel consumption delta | +5 to +15 | % | EVAP purge valve stuck open | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1507 | labs/comlab/comlab/config/proposals/entries.yaml:471 | HC delta | -100 | % | Crankshaft / camshaft position sensor dropout, stall | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1508 | labs/comlab/comlab/config/proposals/entries.yaml:472 | CO delta | -100 | % | Crankshaft / camshaft position sensor dropout, stall | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1509 | labs/comlab/comlab/config/proposals/entries.yaml:473 | NOx delta | -100 | % | Crankshaft / camshaft position sensor dropout, stall | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1510 | labs/comlab/comlab/config/proposals/entries.yaml:477 | HC delta | +300 | ppm | Valve-stem seals / piston rings (oil burning) | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1511 | labs/comlab/comlab/config/proposals/entries.yaml:478 | CO delta | +1.5 | % | Valve-stem seals / piston rings (oil burning) | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
