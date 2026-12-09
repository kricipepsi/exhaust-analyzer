# REVIEW T-AUD-316 (inline, Cowork ruling; tier 1)

**Verdict: ACCEPT, score 1, t=1/1.** Phase 5 ruling slice 1/4 of the 98 CONTRADICTED facts (F0004 .. F0184 in
FACTS.csv order): 25 rulings in `labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv`, row `T-AUD-316`.

- Result: CONTRADICTED upheld 15 (dispute DISPUTE: the code uses the value), PARTLY 7 (FIX), OPEN 3.
- Method: per fact, the evidence packet (`recheck/scratch/phase5/packet.md`: members, verdict quote, source tier)
  and the verdict-era value against today's register value (`recheck/scratch/phase5/stale.py`).
- Ruling rules used (lost alternative: keep every research CONTRADICTED as it stands):
  - CONTRADICTED stands when a tier A-C source gives a different value for the same quantity, or the source denies
    the signature (S019: VVT faults leave trims normal; S032: timing retard leaves O2 unchanged).
  - PARTLY when the source agrees on direction but the number sits inside the healthy band (idle NOx near 0 ppm),
    or when sources disagree on the edge (S029 OEM 20 % total vs S030 trade 10 % per trim).
  - OPEN when the verdict is stale (CK0179, CK0181: the code already holds the S012 trim ranges; S012 is tier D) or
    compares another quantity (CK0240: monitor-enable band, not a charging fault limit; Cowork knowledge says
    < 12.0 V engine running is a plausible charging fault).
- `facts.py build` then `check`: OK, status CONFIRMED 74, CONTRADICTED 88, DESIGN_PARAMETER 512, OPEN 1178,
  PARTLY 256.
