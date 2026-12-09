# REVIEW T-AUD-318 (inline, Cowork ruling; tier 1)

**Verdict: ACCEPT, score 1, t=1/1.** Phase 5 ruling slice 3/4 (F0311 .. F0385): 25 rulings in `RULINGS.csv`, row
`T-AUD-318`. Same rules and packet as T-AUD-316.

- Result: CONTRADICTED upheld 5 (cranking LTFT bands CK0560/0572/0573; instantaneous O2 bias gates CK0627/0631),
  PARTLY 6, OPEN 14.
- 13 of the 14 OPEN are stale verdicts: the no-start rpm (< 600 -> < 400), the cold-start ECT (< 30 -> < 10 °C) and
  the sensor lambda deltas (+/-0.03 -> +/-0.05) were changed after the research; each now sits at or past its source
  edge, but no source states the value, so they stay OPEN. CK0593 (overheat idle > 1000 rpm) is OPEN: no source
  speaks to it.
- `facts.py build` then `check`: OK, status CONFIRMED 74, CONTRADICTED 46, DESIGN_PARAMETER 512, OPEN 1196,
  PARTLY 280.
