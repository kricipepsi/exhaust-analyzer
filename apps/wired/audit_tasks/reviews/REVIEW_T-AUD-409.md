# REVIEW T-AUD-409 (MF-001/MF-005 O2 >= 1.5 survey, read-only; Cowork 2026-12-10)

**Verdict: ACCEPT, score 2, t=1/1.** Opus 5.5 medium headless. Survey `surveys/T-AUD-409_mf_o2_floor.md` (147 lines,
Q1-Q5), committed by Cowork. Docs row: no second review.

## Facts re-derived
- Five headings; only the three created paths in `git status`.
- Quotes hold: `sources/S034.md:573` "Good O2 readings are typically in the 1 to 2% range." (no engine state);
  `S032.md:261-262` "Good O2 reading at the tailpipe should be / under 1%."; `S035.md:15` "Look for 1% or less."
- GASLab is a tailpipe analyser; the survey's sampling-point OPEN is settled as post-cat tailpipe.

## Ruling (CK0514, CK0528: CONFIRMED, kept at 1.5 % SUGGESTIVE)
- 1.5 % sits above the sourced healthy tailpipe ceiling (S032, S035, S023, S040) with a 0.5 margin, and below every
  sourced pre-cat single-cylinder misfire (S040 3.94 %, S066 about 2.5 %). S034's 1-2 % names no engine state or
  sampling point and is outweighed by four sources that do.
- Lost: FIX `> 1.0` (survey candidate): it fires at the healthy ceiling itself; +2 corpus misfire matches, no source
  places the edge there. Lost: a cylinder-scaled floor (no source for a partial-misfire value).
- Limit recorded: behind a working converter a misfire reads 0.44 % (S040 post-cat); no O2 edge separates it.
- Written into RULINGS.csv row CK0484's note (one ruling row per fact: `facts.py` refuses a second anchor for F0246,
  pattern of row CK0352). `facts.py build` and `check`: OK, counts unchanged (CONFIRMED 130, PARTLY 317); four
  `CLAIMS OK`.
