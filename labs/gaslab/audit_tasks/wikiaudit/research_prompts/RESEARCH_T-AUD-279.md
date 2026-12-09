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

## Topic: OBDLab physical constants (PID validator, MAF linearity, VE engine)

Row: T-AUD-279 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-AUD-279_<date>.<tool>.md.
These are literal values in the code of a petrol five-gas and OBD-II diagnostic tool (model years 1990-2010): thresholds, typical ranges, constants or input bounds. The code names no primary source for them. Workshop manuals, SAE J1979/J1930 or OBD documents, and analyser makers' guides are the sources wanted.

1. What values do standard engineering or OBD-II references give for the universal gas constant, the molar mass of dry air, and the specific gas constant of dry air used in ideal-gas volumetric efficiency and MAF calculations (RK0003, RK0049, RK0050)?
2. In four-stroke petrol engine airflow and volumetric efficiency formulas, what conversion factors do SAE or automotive engineering references give for revolutions per intake cycle, seconds per minute when converting RPM to revolutions per second, and the combined four-stroke theoretical MAF denominator factor (RK0004, RK0065, RK0066)?
3. What exact offset and degree-ratio constants do metrology or SAE/OBD-II standards give for converting between degrees Celsius and Kelvin, and between degrees Fahrenheit and degrees Celsius (RK0005, RK0024, RK0025)?
4. What conversion factors do SAE J1979 or metrology references specify for converting OBD-II pressure and mass airflow readings from psi to kPa, from inHg to kPa, and from lb/min to g/s (RK0026, RK0027, RK0028)?
5. What scaling factor is standard in MAF linearity and volumetric efficiency calculations to convert a dimensionless fraction to a percentage (RK0006)?

Sources to try first: Bosch Automotive Handbook; SAE J1979 and SAE J1930; NIST SP 811 (unit conversion factors); OEM workshop manuals of 1990-2010 petrol cars; ASE L1 study guide.

## Claims

| claim_id | source file:line | quantity | value | unit | condition | class | why suspect |
|---|---|---|---|---|---|---|---|
| RK0003 | labs/obdlab/obdlab/core/maf_linearity.py:7 | specific gas constant of dry air | 0.287 | kJ/(kg*K) | dry air R | PHYSICAL_CONSTANT | not checked yet: code literal with no primary source (T-AUD-22); the code cites: research/chunks/pids-protocol/05 |
| RK0004 | labs/obdlab/obdlab/core/maf_linearity.py:8 | 4-stroke theoretical MAF conversion factor | 120.0 | (s/min)*(strokes/cycle) | 2 strokes/rev * 60 s/min = 120 | PHYSICAL_CONSTANT | not checked yet: code literal with no primary source (T-AUD-22); the code cites: research/chunks/pids-protocol/05 |
| RK0005 | labs/obdlab/obdlab/core/maf_linearity.py:9 | Celsius to Kelvin offset | 273.15 | K | T(K) = T(°C) + 273.15 | PHYSICAL_CONSTANT | not checked yet: code literal with no primary source (T-AUD-22); the code cites: research/chunks/pids-protocol/05 |
| RK0006 | labs/obdlab/obdlab/core/maf_linearity.py:10 | percentage multiplier | 100.0 | % | fraction to percent scaling | PHYSICAL_CONSTANT | not checked yet: code literal with no primary source (T-AUD-22); the code cites: research/chunks/pids-protocol/05 |
| RK0024 | labs/obdlab/obdlab/core/pid_ingestion_validator.py:21 | Fahrenheit freezing-point offset | 32.0 | °F | (°F - 32) * 5 / 9 | PHYSICAL_CONSTANT | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §3.2 |
| RK0025 | labs/obdlab/obdlab/core/pid_ingestion_validator.py:21 | Fahrenheit to Celsius degree ratio | 5.0 / 9.0 | °C/°F | (°F - 32) * 5 / 9 | PHYSICAL_CONSTANT | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §3.2 |
| RK0026 | labs/obdlab/obdlab/core/pid_ingestion_validator.py:22 | psi to kPa conversion factor | 6.895 | kPa/psi | pressure unit conversion | PHYSICAL_CONSTANT | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §3.2 |
| RK0027 | labs/obdlab/obdlab/core/pid_ingestion_validator.py:23 | inHg to kPa conversion factor | 3.386 | kPa/inHg | vacuum/pressure unit conversion | PHYSICAL_CONSTANT | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §3.2 |
| RK0028 | labs/obdlab/obdlab/core/pid_ingestion_validator.py:24 | lb/min to g/s conversion factor | 7.559 | (g/s)/(lb/min) | mass airflow unit conversion | PHYSICAL_CONSTANT | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §3.2 |
| RK0049 | labs/obdlab/obdlab/core/ve_engine.py:27 | molar mass of dry air | 28.97 | g/mol | ideal gas VE/MAF calculation | PHYSICAL_CONSTANT | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §10.1 |
| RK0050 | labs/obdlab/obdlab/core/ve_engine.py:29 | universal gas constant | 8.314 | J/(mol*K) | ideal gas law R | PHYSICAL_CONSTANT | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §10.1 |
| RK0065 | labs/obdlab/obdlab/core/ve_engine.py:143 | seconds per minute conversion | 60.0 | s/min | RPM to rev/s conversion | PHYSICAL_CONSTANT | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §10.1 |
| RK0066 | labs/obdlab/obdlab/core/ve_engine.py:143 | 4-stroke engine revolutions per cycle | 2.0 | rev/cycle | 4-stroke intake stroke factor | PHYSICAL_CONSTANT | not checked yet: code literal with no primary source (T-AUD-22); the code cites: OBDLab_KG_Wiki.md §10.1 |
