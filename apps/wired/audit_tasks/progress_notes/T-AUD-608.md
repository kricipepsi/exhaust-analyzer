# T-AUD-608 progress note (slice 9 of the OPEN anchors)

## Readiness
- (a) Starting state matches: `git status --porcelain` empty; branch `audit-T-AUD-fixes-20261211`; header `anchor,status,fix_value,dispute,row,note` (P1); `28 anchors in 16 facts` (P0). Preconditions print `checked`, no MISSING. HEAD `c1f60388`.
- (b) Test fails for intended reason: `check_slice_566.py T-AUD-608 9 | tail -1` -> `FAIL slice 9: 16 error(s); ` (each fact: `0 RULINGS rows by T-AUD-608, want 1`).
- (c) Decisive expected value, derived from the slice file: 16 distinct facts, so 16 rows with `row`=T-AUD-608, one per fact on its first slice anchor; step 1 must print `OK slice 9: 16 facts;`.
- (d) No contradiction or missing decision prevents the work.
- (e) Teach-back: append one RULINGS.csv row per slice-9 fact, ruled from the local library per R1-R3, then rebuild FACTS.csv with `facts.py build`. The decisive check is Verification step 1 `OK slice 9: 16 facts;` with step 2 `OK facts`.

## Assumptions worked past
- Per T-AUD-607's note, `facts.py check` fails a PARTLY row with an empty `fix_value`, though R3 allows it. Every PARTLY row here carries a short `fix_value` (the source value or "direction only: ...").

## BASE_COUNTS (Verification step 3, before the first row)
CONFIRMED 466, CONTRADICTED 6, DESIGN_PARAMETER 759, OPEN 82, PARTLY 766.
- `cacc.md` (research/answers, class `answer`) cited for W0429 and W0738 is a capture of the Clean Air Car Check checklist. It holds no answer prose, only the source text, and the research answer deep_A_physics_legal.gemini.md:55-59 quotes the same lines from cleanaircarcheck.com. R1 allows an answer line that holds the source text. Neither file names 5gasdiagnostic.com.
- F1697 and F1902 (same PCV condition) are CONFIRMED on Random-Misfire Page2.md:201, which names a leaky PCV valve, or one that flows too much air. That is the stuck-open case, so it is not a different condition. T-AUD-607 ruled the sibling F1695 PARTLY on a different source (a disconnected PCV hose). Both fact rows cite the same line.
- The 5 ECU-vs-tailpipe gap facts (F1605, F1611, F1612, F1613, F1615) are PARTLY, direction only. Each source states that the sensor reading departs from the true exhaust and gives the direction. None gives a lambda gap size.
- F1167 (-10 deg) is DESIGN_PARAMETER: it is the trigger of the tool's own symptom flag `ff_timing_retard_severe`. F1193 (< 15 deg BTDC at 4000 rpm) is OPEN: it is a diagnostic floor that a source could publish, but none in the library does.
- Tooling: `impl_guard` refused a helper script under `C:/4DApp/recheck/` because the path is outside Files to touch. The rows were appended by a Python script on stdin instead, and the script wrote no file. The Bash wrapper refused one long heredoc, so the append ran in 2 halves of 8 rows. Each half checked every quote against its file before it wrote.

## Rulings (16 facts)
| fact | anchor | status | source |
|---|---|---|---|
| F1697 | W0617 | CONFIRMED | Random-Misfire Page2.md:201, leaky PCV valve leans the mixture at idle |
| F1552 | W0241 | PARTLY | Science of Vehicle Emissions.md:389, misfire raises O2 (no %); AS A DIAGNOSTIC TOOL.md:74 one dead plug O2 2.18 % |
| F1630 | W0429 | PARTLY | cacc.md:230, healthy post-cat NOx well under 500 ppm |
| F1743 | W0738 | PARTLY | cacc.md:223, no-EGR NOx 2000-4000 ppm pre-catalyst |
| F1902 | W1115 | CONFIRMED | Random-Misfire Page2.md:201 (as F1697) |
| F1605 | W0343 | PARTLY | AS A DIAGNOSTIC TOOL.md:154, dead cylinder O2 makes PCM go rich |
| F1611 | W0372 | PARTLY | AS A DIAGNOSTIC TOOL.md:154 |
| F1612 | W0373 | PARTLY | understanding5gas:192, biased O2 sensor |
| F1613 | W0374 | PARTLY | Exhaust Analysis Using 4 and 5 Gas Analyzers.md:283, upstream leak false lean |
| F1615 | W0395 | PARTLY | AS A DIAGNOSTIC TOOL.md:154 |
| F2079 | W1696 | CONFIRMED | eudr-1998-69.md:1295, Directive 98/69/EC Brettschneider term 3.5 |
| F0962 | OW0339 | PARTLY | Analyzing Ignition Misfires_0106ta.md:47, stuck-open EGR gives lean misfire |
| F1161 | TW0109 | OPEN | no source |
| F1167 | TW0137 | DESIGN_PARAMETER | tool flag cut-off |
| F1193 | TW0293 | OPEN | no source |
| F1197 | TW0305 | PARTLY | REVISION DATE NOVEMBER 9, 2015.md:1147, Type A 20 % idle to 5 % at high rpm/load |

No CONTRADICTED row.

## VERIFICATION GATE
- Preconditions: `checked`, no MISSING.
- facts build: `wrote FACTS.csv and FACT_MEMBERS.csv`.
- Step 1: `OK slice 9: 16 facts; CONFIRMED=3 DESIGN_PARAMETER=1 OPEN=2 PARTLY=10` (before the rows: `FAIL slice 9: 16 error(s); `).
- Step 2: `OK facts: 2079 facts, 3797 claims; domain code claims 923 each in one fact; status CONFIRMED 469, CONTRADICTED 6, DESIGN_PARAMETER 760, OPEN 68, PARTLY 776`.
- Step 3: CONFIRMED 469, CONTRADICTED 6, DESIGN_PARAMETER 760, OPEN 68, PARTLY 776. Changes from BASE_COUNTS: CONFIRMED +3, DESIGN_PARAMETER +1, OPEN -14, PARTLY +10. CONTRADICTED is unchanged. The net is 0, and the changes match the 16 rows (2 stay OPEN).
- Step 4, after commit 1: only this note was untracked. FACT_MEMBERS.csv did not change in the build.

## CODE REVIEW
- No code changed. The diff is 16 appended RULINGS.csv lines (no existing line edited: `git diff` showed 16 insertions and 0 deletions in RULINGS.csv) and 16 changed FACTS.csv status lines.
- Every non-OPEN, non-DESIGN_PARAMETER note matches the R3 format, and every quote was checked against its file twice: by the append script, then by Step 1.
- Every PARTLY row has a `fix_value`, because `facts.py check` requires it. Step 2 is OK.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to commit 1 | 2026-12-12T17:31:04Z | 2026-12-12T17:38:38Z | 7.6 (computed with python) | ABSENT |
| first action to finish line | 2026-12-12T17:31:04Z | 2026-12-12T17:39:31Z | 8.4 (computed with python) | ABSENT |
