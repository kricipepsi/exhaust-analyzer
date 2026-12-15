# REVIEW T-AUD-450 (wiki-only slice D06, local ruling; Cowork 2026-12-11)

**Verdict: ACCEPT, score 2, t=1/1.** Opus 5.5 medium headless. Data row: no second review.

## Facts re-derived
- `dslice.py check T-AUD-450 D06_wiki_only.csv`: `OK T-AUD-450: 25 facts, CONFIRMED=1 PARTLY=6 CONTRADICTED=0
  DESIGN_PARAMETER=0 OPEN=18, questions=8`, exit 0 (Cowork re-run). Commits a6c64de5, 64d92910: own files only.
- OW0228 CONFIRMED (narrowband swing 0.1-0.9 V): L0053 states 0.1 V lean / 0.9 V rich in closed loop, no rpm
  named; warm idle is closed loop. Accepted.
- PARTLY rows checked against their source values: OW0181 light-off 250-300 C (L0705, untiered); OW0229 2-5 Hz vs
  5-7 /s at 2500 rpm (other rpm); OW0231 25-35 kPa vs 27 kPa (a point, L0936); OW0234 trim band vs "beyond 10 %";
  OW0236, OW0240 one end of the band only. Each is weaker than the wiki claim, as PARTLY says.
- Tier X evidence (L0913 compiled textbook excerpt) kept out of verdicts; near-misses named in why_suspect.

## Applied
- `recheck/scratch/accept_dslice.sh 450 D06`: RULINGS.csv, prompt RESEARCH_T-AUD-450 (8 questions, 18 facts),
  facts build + check, answer row T-AUD-480.
