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

## Topic: typical gas values of the COMLab case library (`entries.yaml`), part 4 of 4

Row: T-AUD-274 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-AUD-274_<date>.<tool>.md.
These are literal values in the code of a petrol five-gas and OBD-II diagnostic tool (model years 1990-2010): thresholds, typical ranges, constants or input bounds. The code names no primary source for them. Workshop manuals, SAE J1979/J1930 or OBD documents, and analyser makers' guides are the sources wanted.

1. For a 1990-2010 petrol engine, what narrowband oxygen sensor voltage (in V) does a primary or OEM/trade source give as characteristic of a lean-biased oxygen sensor fault (CK1538) and of a rich-biased oxygen sensor fault (CK1543)?
2. For a 1990-2010 petrol engine, what relative percentage change in tailpipe HC emissions (compared with normal baseline operation) does a source give for a spark plug misfire (CK1534), a lean-biased oxygen sensor (CK1539), a rich-biased oxygen sensor (CK1544), and a stuck-open EGR valve (CK1548)?
3. For a 1990-2010 petrol engine, what relative percentage change in tailpipe CO emissions (compared with normal baseline operation) does a source give for a spark plug misfire (CK1535), a lean-biased oxygen sensor (CK1540), a rich-biased oxygen sensor (CK1545), and a stuck-open EGR valve (CK1549)?
4. For a 1990-2010 petrol engine, what relative percentage change in tailpipe NOx emissions (compared with normal baseline operation) does a source give for a spark plug misfire (CK1536), a lean-biased oxygen sensor (CK1541), a rich-biased oxygen sensor (CK1546), and a stuck-open EGR valve (CK1550)?
5. For a 1990-2010 petrol engine, what relative percentage change in fuel consumption (compared with normal baseline operation) does a source give for a spark plug misfire (CK1537), a lean-biased oxygen sensor (CK1542), a rich-biased oxygen sensor (CK1547), and a stuck-open EGR valve (CK1551)?

Sources to try first: Bosch Automotive Handbook; OEM workshop manuals of 1990-2010 petrol cars; MOTOR and MOTOR Age five-gas diagnostic articles; ASE L1 Advanced Engine Performance study guide; analyser makers' application notes (Bosch, Snap-on, AVL, Sensors Inc.); SAE J1979 and J1930; EPA and CARB I/M manuals.

## Claims

| claim_id | source file:line | quantity | value | unit | condition | class | why suspect |
|---|---|---|---|---|---|---|---|
| CK1534 | labs/comlab/comlab/config/proposals/entries.yaml:516 | HC delta | 0 | % | Spark plug misfire | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1535 | labs/comlab/comlab/config/proposals/entries.yaml:517 | CO delta | +60 | % | Spark plug misfire | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1536 | labs/comlab/comlab/config/proposals/entries.yaml:518 | NOx delta | -40 | % | Spark plug misfire | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1537 | labs/comlab/comlab/config/proposals/entries.yaml:519 | fuel consumption delta | +6 | % | Spark plug misfire | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1538 | labs/comlab/comlab/config/proposals/entries.yaml:521 | O2 sensor voltage | 0.1 | V | Oxygen sensor (0.1V lean bias) | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1539 | labs/comlab/comlab/config/proposals/entries.yaml:522 | HC delta | +249 | % | Oxygen sensor (0.1V lean bias) | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1540 | labs/comlab/comlab/config/proposals/entries.yaml:523 | CO delta | +150 | % | Oxygen sensor (0.1V lean bias) | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1541 | labs/comlab/comlab/config/proposals/entries.yaml:524 | NOx delta | +33 | % | Oxygen sensor (0.1V lean bias) | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1542 | labs/comlab/comlab/config/proposals/entries.yaml:525 | fuel consumption delta | +11 | % | Oxygen sensor (0.1V lean bias) | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1543 | labs/comlab/comlab/config/proposals/entries.yaml:527 | O2 sensor voltage | 0.9 | V | Oxygen sensor (0.9V rich bias) | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1544 | labs/comlab/comlab/config/proposals/entries.yaml:528 | HC delta | +317 | % | Oxygen sensor (0.9V rich bias) | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1545 | labs/comlab/comlab/config/proposals/entries.yaml:529 | CO delta | +410 | % | Oxygen sensor (0.9V rich bias) | TYPICAL_RANGE | 0.9 V O2 rich bias (O2_SENSOR_BIASED_HIGH) causes the ECU to lean out fueling, yielding low CO (W1564 0.0–0.2 % vol, W0485 lambda > 1.0) rather than +410% CO; NOT LIVE (T-AUD-23c): config/proposals/entries.yaml is loaded by no code |
| CK1546 | labs/comlab/comlab/config/proposals/entries.yaml:530 | NOx delta | +61 | % | Oxygen sensor (0.9V rich bias) | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1547 | labs/comlab/comlab/config/proposals/entries.yaml:531 | fuel consumption delta | +9 | % | Oxygen sensor (0.9V rich bias) | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1548 | labs/comlab/comlab/config/proposals/entries.yaml:534 | HC delta | +169 | % | EGR valve (stuck open) | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1549 | labs/comlab/comlab/config/proposals/entries.yaml:535 | CO delta | +34 | % | EGR valve (stuck open) | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1550 | labs/comlab/comlab/config/proposals/entries.yaml:536 | NOx delta | +3 | % | EGR valve (stuck open) | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
| CK1551 | labs/comlab/comlab/config/proposals/entries.yaml:537 | fuel consumption delta | +11 | % | EGR valve (stuck open) | TYPICAL_RANGE | not checked yet: code literal with no primary source (T-AUD-22) |
