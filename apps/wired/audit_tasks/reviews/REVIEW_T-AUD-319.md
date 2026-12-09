# REVIEW T-AUD-319 (inline, Cowork ruling; tier 1)

**Verdict: ACCEPT, score 1, t=1/1.** Phase 5 ruling slice 4/4 (F0386 .. F1520, 23 facts): rulings in `RULINGS.csv`,
row `T-AUD-319`. Same rules and packet as T-AUD-316.

- Result: CONTRADICTED upheld 2 (CK0657 downstream O2 >= 0.6 V is the healthy value; W0126 HC 1200 ppm at 2500 rpm is
  the non-cat idle limit, S009 gives 200 ppm, wiki only), PARTLY 7, CONFIRMED 3, OPEN 11.
- CONFIRMED 3: GK0054, GK0056, GK0174 were fixed after the research to 0.3 % vol idle CO, the value the tier A
  sources state (S009, S002, S001).
- OPEN 11: stale lambda deltas (now +/-0.05), stale trim rails RK0031/RK0032 (tier D only), and the era lambda
  tolerances CK1386/CK1391 (the verdict compared tailpipe lambda; the code gates the OBD-analyser difference).
- `facts.py build` then `check`: OK, status CONFIRMED 77, CONTRADICTED 25, DESIGN_PARAMETER 512, OPEN 1207,
  PARTLY 287.
