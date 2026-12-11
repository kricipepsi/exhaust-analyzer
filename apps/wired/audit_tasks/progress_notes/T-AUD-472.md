# T-AUD-472 progress note

## Readiness
(a) Starting state matches task: branch `audit-T-AUD-446`; `git status --porcelain` lists only T-AUD-469..471 files (parallel rows); frame printed P0 `wrote RULING_T-AUD-472.csv (25 facts) and QUESTIONS_T-AUD-472.csv (header only)`. Preconditions printed `checked`, no MISSING.
(b) Test fails for intended reason: step 1 has not passed yet because all 25 `verdict` cells are empty (frame only); it will pass once each row carries an R3/R4-valid verdict.
(c) Decisive expected value: 25 facts, all DIAGNOSTIC_THRESHOLD fault-signature bands from `labs/gaslab/gaslab/data/gas_lab_ontology.yaml:343-525` (GAS_WIKI §7.19-§7.28); step 1 must print `OK T-AUD-472: 25 facts, ` + per-verdict counts + `questions=N` with N <= 9.
(d) No contradiction or missing decision: R1-R7 cover every choice; the sibling row T-AUD-470 shows the cited pattern (qualitative chart rows ruled PARTLY on L0124, tier C).
(e) Teach-back: I fill verdict/evidence columns of RULING_T-AUD-472.csv for 25 ontology signature bands from searches of both local corpora, and group the OPEN ones into at most 9 questions in QUESTIONS_T-AUD-472.csv. The decisive check is `dslice.py check T-AUD-472 ...` printing P1 with exit 0.

## Assumptions worked past
- These are fault signatures the wiki presents as true of engines, so DESIGN_PARAMETER is not used (R3), even where a band edge is the analyser maximum (20000 ppm, 15 %).
- Rule used to split PARTLY from OPEN: PARTLY only when the source names the fault (or its direct mechanism) and the quantity. A general gas relation (for example "high CO goes with low O2", L0158; "higher CO tends to lower NOx", L0157) is not fault-specific, so it goes to `why_suspect` as near-miss evidence and the fact stays OPEN.
- L0720 (tier B, NON-PETROL tag) table row `14.5 0.61 1.026` is read as the 700 rpm row (first row of Table 6, columns CO2 / O2 / lambda). The authors suspect oil entry through leaking valve seals at idle for this high-mileage spark-ignition car; the fault is not confirmed. This gives PARTLY for the four valve-seal facts, never CONFIRMED.
- POA_SIGNATURE (W1624) and the 20000 ppm / 15 % upper edges are analyser maxima in a catch-all band, but the wiki presents the band as a fault signature, so R3 forbids DESIGN_PARAMETER; ruled OPEN.

## Search log
Each fact used at most 6 `find` calls (main + delta for 1-3 regexes per fault family). Regexes are in each row's `searches` cell. Documents read: L0124 1-27, L0010 127-156 (tier X, not used), L0122 1-54, L0157 40-144, L0158 40-134, L0720 230-319.

## Verdicts
| anchor | fault / quantity | verdict | source |
|---|---|---|---|
| W1592, W1593 | FPR rupture O2, NOx | OPEN Q01 | - |
| W1596, W1598, W1599, W1600 | GDI HPFP seal leak HC, CO2, O2, NOx | OPEN Q01 | - |
| W1605, W1606, W1608, W1609 | worn valve seals CO, CO2, NOx, lambda | PARTLY | L0720 (B, NON-PETROL) |
| W1611, W1612, W1620, W1621 | worn rings idle HC, CO; 2500 rpm CO, lambda | OPEN Q02 | - |
| W1619 | worn rings HC 2500 rpm | PARTLY | L0157 (C) |
| W1624 | POA CO2 | OPEN Q03 | - |
| W1646, W1653, W1654, W1656 | EGR closed HC; EGR open CO, CO2, NOx | OPEN Q04 | - |
| W1652 | EGR open HC | PARTLY | L0157 (C) |
| W1664, W1666, W1667 | EVAP canister HC, CO2, O2 | OPEN Q05 | - |
| W1665 | EVAP canister CO | PARTLY | L0122 (C) |

## Notes on tooling
- One long heredoc command was refused by the shell wrapper (`unexpected EOF while looking for matching '`); a throwaway script under `C:/4DApp/recheck/` was refused by impl_guard (not in Files to touch). The fill ran as five shorter `python -I -` heredocs, each a csv read-modify-write of RULING_T-AUD-472.csv, then two writes of QUESTIONS_T-AUD-472.csv. No other path was written.

## VERIFICATION GATE
- Step 1: `timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/scratch/dslice.py check T-AUD-472 C:/4DApp/external_research/backlog_20261210/D28_wiki_only.csv`
  -> `OK T-AUD-472: 25 facts, CONFIRMED=0 PARTLY=7 CONTRADICTED=0 DESIGN_PARAMETER=0 OPEN=18, questions=5`, exit=0. P1 met. Previous state (25 empty verdicts after the frame) is gone: 0 empty verdicts.
- Step 2: `git status --porcelain` -> only `?? ...T-AUD-472` files (note, RULING, QUESTIONS) and the parallel row T-AUD-473 files (note, RULING, QUESTIONS). RESULT_T-AUD-472.md is written after this run.
- Verdict: CLEAN.

## CODE REVIEW
- No code changed. Data review: 7 PARTLY rows each have local_id, a verbatim quote (step 1 checks it), source_value, fix_value and a one-sentence note naming the condition difference; 18 OPEN rows have empty local_id/quote/values and a question id. No CONFIRMED/CONTRADICTED, so no tier A-C petrol gate needed. No tier X source carries a verdict. L0128 and 4D rule text not used.
- Verdict: CLEAN.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to verification | 2026-12-11T00:06:08Z | 2026-12-11T00:13:17Z | 7.15 | ABSENT |
Minutes computed with a python datetime one-liner from `date -u` readings. Stop rule (55 min) not reached.
