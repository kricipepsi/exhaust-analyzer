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

## Topic: catalyst and post-catalyst logic (wiki 07), part 2 of 2

Row: T-GASA-51 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-GASA-51_<date>.<tool>.md.

These claims are diagnostic trip thresholds of a petrol five-gas and OBD-II tool (model years 1990–2010). Emissions research papers do not state them; workshop manuals, OBD documents, and analyser makers' guides are the sources wanted.

1. What tailpipe O2 concentration (% vol) does a petrol workshop, OBD, or five-gas analyser source give for a weak three-way catalyst at 2500 rpm hot (W0888), for a weak catalyst at low idle after cooling (W0892), and for a dead or poisoned catalyst at both idle and 2500 rpm (W0899)?
2. What tailpipe CO concentration (% vol) does a source give for a weak catalyst at 2500 rpm hot (W0889), for a weak catalyst at low idle after cooling (W0893), and for a dead or poisoned catalyst at both idle and 2500 rpm (W0898)?
3. What tailpipe HC concentration (ppm) does a source give for a weak catalyst at 2500 rpm hot (W0890), for a weak catalyst at low idle after cooling (W0894), and for a dead or poisoned catalyst at both idle and 2500 rpm (W0897)?
4. What tailpipe CO2 concentration (% vol) does a source give for a weak catalyst at low idle after cooling (W0891), for a dead or poisoned catalyst at both idle and 2500 rpm (W0896), and for a catalyst failing to oxidise on an otherwise healthy petrol engine at 2500 rpm (W0902)?
5. What tailpipe lambda value does a source give for a weak catalyst at low idle after cooling (W0895)?
6. When lambda is within window on an inactive catalyst, above what simultaneous tailpipe O2 and CO concentration (% vol) does a source place both gases (W0903)?
7. What fuel trim value (%) does a petrol OBD-II diagnostic source give as the signature of phosphorus/zinc (P/Zn) catalyst poisoning from oil burning (W0906)?
8. Above what voltage (V) does a petrol OBD-II or workshop source consider a narrowband pre-catalyst O2 sensor stuck rich when masking a rich-running engine (W0910)?

Sources to try first: Bosch Automotive Handbook, OEM workshop manuals of 1990–2010 petrol cars, MOTOR or MOTOR Age five-gas diagnostic articles, the ASE L1 study guide, and analyser makers' application notes (Bosch, Snap-on, AVL, Sensors Inc.).

## Claims

| claim_id | source file:line | quantity | value | unit | condition | class | why suspect |
|---|---|---|---|---|---|---|---|
| W0888 | wiki/07_catalyst_postcat_logic.md:80 | O2 | < 0.5 | % vol | weak catalyst, 2500 rpm hot | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0889 | wiki/07_catalyst_postcat_logic.md:80 | CO | < 0.2 | % vol | weak catalyst, 2500 rpm hot | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0890 | wiki/07_catalyst_postcat_logic.md:80 | HC | < 35 | ppm | weak catalyst, 2500 rpm hot | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0891 | wiki/07_catalyst_postcat_logic.md:80 | CO2 | 13.5–14.5 | % vol | weak catalyst, low idle cooled | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0892 | wiki/07_catalyst_postcat_logic.md:80 | O2 | 0.3–0.7 | % vol | weak catalyst, low idle cooled | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0893 | wiki/07_catalyst_postcat_logic.md:80 | CO | 0.5–0.9 | % vol | weak catalyst, low idle cooled | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0894 | wiki/07_catalyst_postcat_logic.md:80 | HC | 75–125 | ppm | weak catalyst, low idle cooled | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0895 | wiki/07_catalyst_postcat_logic.md:80 | lambda | ≈ 1.000 | - | weak catalyst, low idle cooled | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0896 | wiki/07_catalyst_postcat_logic.md:81 | CO2 | < 13.5 | % vol | dead / poisoned catalyst, both speeds | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0897 | wiki/07_catalyst_postcat_logic.md:81 | HC | > 100 | ppm | dead / poisoned catalyst, both speeds | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0898 | wiki/07_catalyst_postcat_logic.md:81 | CO | > 0.5 | % vol | dead / poisoned catalyst, both speeds | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0899 | wiki/07_catalyst_postcat_logic.md:81 | O2 | > 0.5 | % vol | dead / poisoned catalyst, both speeds | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0902 | wiki/07_catalyst_postcat_logic.md:83 | CO2 cat failing to oxidise | < 14 | % vol | healthy engine, 2500 rpm | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0903 | wiki/07_catalyst_postcat_logic.md:83 | O2 and CO both above | > 0.5 | % vol | λ in window, inactive cat | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0906 | wiki/07_catalyst_postcat_logic.md:94 | fuel trims | ≈ 0 | % | P/Zn poisoning oil-burn signature | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
| W0910 | wiki/07_catalyst_postcat_logic.md:113 | pre-cat O2 sensor stuck rich | > ~0.7 | V | narrowband, masked rich engine | DIAGNOSTIC_THRESHOLD | not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source |
