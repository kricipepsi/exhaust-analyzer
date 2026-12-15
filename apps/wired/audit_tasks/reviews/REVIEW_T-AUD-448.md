# REVIEW T-AUD-448 (wiki-only slice D04, local ruling; Cowork 2026-12-11)

**Verdict: ACCEPT, score 2, t=1/1.** Opus 5.5 medium headless (run 3; runs 1-2 stopped at readiness, no verdict
filled). Data row: no second review.

## Facts re-derived
- `dslice.py check T-AUD-448 D04_wiki_only.csv`: `OK T-AUD-448: 25 facts, CONFIRMED=2 PARTLY=2 CONTRADICTED=0
  DESIGN_PARAMETER=1 OPEN=20, questions=6`, exit 0 (Cowork re-run). Commits 0feefcba, 1ef37d3c: own files only.
- OW0081 CONFIRMED (0.45 V centreline): L0715 "a lambda of 1 ... 450 mV" for a zirconia narrowband sensor.
- OW0096 CONFIRMED (18-22 inHg idle vacuum, sea level): L0055 states the same range and condition.
- OW0095 PARTLY (MAP 25-35 kPa): L0055's own numbers converted (29.5 - 18..22 inHg -> about 25-39 kPa absolute);
  a conversion, so PARTLY, not CONFIRMED. Accepted.
- OW0037 PARTLY (VE > 90 % at NA idle): L0686 is an untiered natural-gas HCCI model assuming 85 % at 600 rpm;
  fix_value 85 %. DISPUTE raised to the operator in chat (Cowork knowledge: VE at closed-throttle idle referenced
  to ambient density is far below 90 %; > 90 % is plausible only referenced to manifold density). Stays PARTLY with
  fix 85 %; the fact is not CONFIRMED.
- F0846 DESIGN_PARAMETER: the tool's own drive-cycle state enum.

## Applied
- `recheck/scratch/accept_dslice.sh 448 D04`: RULINGS.csv, prompt RESEARCH_T-AUD-448 (6 questions, 20 facts),
  facts build + check, answer row T-AUD-478.
