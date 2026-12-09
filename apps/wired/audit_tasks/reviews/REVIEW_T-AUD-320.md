# REVIEW T-AUD-320 (inline, Cowork ruling; tier 1)

**Verdict: ACCEPT, score 1, t=1/1.** Phase 5 ruling of the 9 facts whose member verdicts disagreed (status OPEN,
note `verdicts disagree`): 9 rulings in `RULINGS.csv`, row `T-AUD-320`.

- Result: CONFIRMED 2 (F0035 narrowband lean < 0.4 V, S017 tier A; F0222 CO2 ceiling ~16 %, S023/S014),
  CONTRADICTED 1 (F0099: fixed O2 bias voltage gates sit in the healthy range, DISPUTE), PARTLY 6.
- Three of the disagreements came from stale verdicts (F0154, F0297, F0298: the code changed after the research).
- `facts.py build` then `check`: OK, status CONFIRMED 79, CONTRADICTED 26, DESIGN_PARAMETER 512, OPEN 1198,
  PARTLY 293; no fact keeps the note `verdicts disagree`.
