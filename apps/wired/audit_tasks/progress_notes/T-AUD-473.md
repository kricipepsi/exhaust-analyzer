# T-AUD-473 progress note

Task: `repo/apps/wired/audit_tasks/T-AUD-473_dslice_473(2).md` (slice D29, 11 still-OPEN facts). plan: NONE.

## Readiness challenge

- (a) Starting state matches: branch `audit-T-AUD-446`; `git status --porcelain` showed only the RULING/QUESTIONS files and
  notes of T-AUD-471 and T-AUD-472 (parallel rows); the frame printed P0
  `wrote RULING_T-AUD-473.csv (11 facts) and QUESTIONS_T-AUD-473.csv (header only)`. Preconditions printed `checked`, no
  `MISSING`. Repo HEAD `151d0627cda9f2e345267a969f6d4a3d9d20b0da`.
- (b) Step 1 fails for the intended reason on the unfilled frame: `FAIL QUESTIONS_T-AUD-473.csv: no question rows` and
  `FAIL W1669: verdict '' not one of [...]` (exit 1).
- (c) Expected decisive value derived independently: 11 facts in the frame (`csv.DictReader` count) = P0 count; P1 must
  read `OK T-AUD-473: 11 facts, ...` with verdict counts that sum to 11.
- (d) No contradiction prevents work. `dslice.py check` lets PARTLY rest on tier B-D for a LEGAL_LIMIT (only CONFIRMED and
  CONTRADICTED need tier A), which agrees with R4.
- (e) Teach-back: I fill the verdict columns of `RULING_T-AUD-473.csv` for 11 wiki facts (EVAP, EGR-dilution-misfire and
  internal-coolant-leak gas bands, and two UK idle-CO facts) from searches of both local corpora, and group the OPEN facts
  into questions in `QUESTIONS_T-AUD-473.csv`. The decisive check is `dslice.py check` printing P1 with exit 0.

## Assumptions worked past

- W1671 (EGR-dilution misfire CO 1.5-15 % vol): L0157 (tier C, Toyota training text) states "High HC, low CO, and high
  O2" for a misfire from lean or EGR-diluted mixture, with no rpm. I read the general analyser rule as covering idle and
  ruled CONTRADICTED; the source gives a direction ("low"), not a number, so `fix_value` is "low CO". If the reviewer reads
  the missing rpm as a different condition, the row moves to PARTLY with the same evidence.
- W1694/W1695: the only local evidence is the Swedish idle CO limit (L0526, tier B: 0.5 % vol at idle for 1989+ SI
  cars, 0.3 % at higher rpm). Another jurisdiction is a different condition, so both rows are PARTLY, not CONFIRMED.
- W1669: "rich mixture" with no number is "same direction" (PARTLY) against the wiki band lambda 0.5-1.0.
- Quotes from L0157 start with a U+2022 bullet that the console printed as a replacement character; the bytes are
  `e2 80 a2` (valid UTF-8), so the quote is kept verbatim with the bullet.

## Rulings

| anchor | verdict | local_id (tier) | basis |
|---|---|---|---|
| W1669 EVAP lambda 0.5-1.0 | PARTLY | L0158 (D) | saturated canister: rich mixture, no lambda value |
| W1670 EGR misfire HC 500-20000 ppm | PARTLY | L0157 (C) | high HC, no ppm |
| W1671 EGR misfire CO 1.5-15 % | CONTRADICTED | L0157 (C) | low CO for lean or EGR-diluted misfire |
| W1672 EGR misfire CO2 0-14 % | PARTLY | L0157 (C) | CO2 decreases with any misfire |
| W1675 EGR misfire lambda 0.97-1.03 | OPEN Q01 | - | no lambda stated anywhere |
| W1688/W1690/W1692/W1693 coolant leak HC/CO2/NOx/lambda | OPEN Q02 | - | no gas values for coolant in the cylinder |
| W1694 CO idle legal limit 0.5 % (UK date range) | PARTLY | L0526 (B) | Swedish 0.5 % idle limit, 1989+ cars |
| W1695 CO 0.3-0.5 % not a fault | PARTLY | L0526 (B) | same Swedish limit; L0557 untiered, L0720 B NON-PETROL |

Find calls per fact (R2 cap 6): W1669 4; EGR facts 4; coolant facts 6; W1694 6; W1695 4.

## VERIFICATION GATE

```
$ timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/scratch/dslice.py check T-AUD-473 C:/4DApp/external_research/backlog_20261210/D29_wiki_only.csv
OK T-AUD-473: 11 facts, CONFIRMED=0 PARTLY=5 CONTRADICTED=1 DESIGN_PARAMETER=0 OPEN=5, questions=2
exit 0
$ git status --porcelain
?? apps/wired/audit_tasks/progress_notes/T-AUD-472.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-473.md
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-472.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-473.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-472.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-473.csv
```
Step 1: P1, exit 0. The earlier decisive failure (`no question rows`, empty verdicts) is absent. Step 2: only this row's
files and the parallel row T-AUD-472's files (the RESULT is written after this run).

## CODE REVIEW

No code changed. Data review: the frame columns and row order are unchanged (step 1 checks them against the slice); both
CSVs were written with `csv.DictWriter` and LF endings like the sibling files; every non-OPEN quote was copied by line
number from the source file, and step 1 found each one verbatim; no verdict rests on L0128, a tier X document or 4D rule
text. Open point for review: W1671 CONTRADICTED rests on a direction ("low CO"), not a number.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck, search, rule, verify | 2026-12-11T00:07:26Z | 2026-12-11T00:12:57Z | 5.5 | ABSENT (no context meter in this session) |
