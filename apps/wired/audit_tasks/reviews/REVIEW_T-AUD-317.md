# REVIEW T-AUD-317 (inline, Cowork ruling; tier 1)

**Verdict: ACCEPT, score 1, t=1/1.** Phase 5 ruling slice 2/4 (F0185 .. F0310): 25 rulings in `RULINGS.csv`, row
`T-AUD-317`. Same rules and packet as T-AUD-316 (`REVIEW_T-AUD-316.md`).

- Result: CONTRADICTED upheld 3 (CK0388 lambda delta inside sensor error; CK0406 exhaust-leak HC rise denied by S032;
  CK0559 cranking LTFT band denied by S030/S027 KAM), PARTLY 18, OPEN 4.
- Stale verdicts (the code changed after the research): CK0397 triangle [14,16] -> [14,18]; CK0445 MAP < 40 -> > 50;
  CK0553/CK0555 rpm < 600 -> < 400; CK0482 P0300-P0304 -> P0300-P0312; CK0535/W0185 CO 0.5/0.45 -> 0.3. The stale
  members that now agree with their source and have no stated threshold are OPEN, not CONFIRMED (fail-closed).
- CK0535 carries DISPUTE for its live conflict member CK0544 (NF-002 CO <= 0.05 %, below the S014 analyser MPE).
- `facts.py build` then `check`: OK, status CONFIRMED 74, CONTRADICTED 66, DESIGN_PARAMETER 512, OPEN 1182,
  PARTLY 274.
