# REVIEW T-AUD-457 (wiki-only slice D13, local ruling; Cowork 2026-12-11)

**Verdict: ACCEPT, score 2, t=1/1.** Opus 5.5 medium headless. Data row: no second review.

## Facts re-derived
- `dslice.py check T-AUD-457 D13_wiki_only.csv`: `OK T-AUD-457: 25 facts, CONFIRMED=3 PARTLY=3 CONTRADICTED=0
  DESIGN_PARAMETER=0 OPEN=19, questions=6`, exit 0 (Cowork re-run). Commits d2c5c9b2, 92b39d46: own files only.
- TW0448, TW0449 CONFIRMED (CO2 14.5-16 % at idle, working converter): L0929 table. TW0515 CONFIRMED (calculated
  load 100 % at WOT): L0026. Accepted.
- TW0450 PARTLY (NOx engine-out 120.83 ppm vs tailpipe < 100 ppm): condition differs. Accepted.
- **TW0487 (MAP at cranking 25-35 kPa) PARTLY, DISPUTE raised to the operator in chat.** L0563 (tier B, one
  research GDI engine) gives a 650 mbar minimum at 280 rpm cranking, closed throttle. Cowork knowledge agrees with
  L0563: a cranking engine cannot pull idle-level vacuum, so cranking MAP sits well above 25-35 kPa. One research
  engine does not make CONTRADICTED under R3; the PARTLY fix_value (65 kPa) records the source. A fix row for the
  wiki value follows if a second source agrees.

## Applied
- `recheck/scratch/accept_dslice.sh 457 D13`: RULINGS.csv, prompt RESEARCH_T-AUD-457 (6 questions, 19 facts),
  facts build + check, answer row T-AUD-487.
