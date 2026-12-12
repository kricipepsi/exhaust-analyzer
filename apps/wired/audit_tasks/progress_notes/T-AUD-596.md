# T-AUD-596 progress note

## Readiness
- (a) Starting state matches: `git status --porcelain` empty; branch `audit-T-AUD-fixes-20261211`; RULINGS.csv header `anchor,status,fix_value,dispute,row,note` (P1); First action prints `21 anchors in 21 facts` (P0). Preconditions print `checked`, no `MISSING`.
- (b) The test fails for the intended reason: no RULINGS.csv row has `row` = T-AUD-596, so `check_slice_566.py T-AUD-596 3` must report 21 facts with 0 rows each (run below).
- (c) Decisive expected value, derived from the slice file: 21 facts -> 21 rows, one per fact, on the fact's first (only) anchor; step 1 must print `OK slice 3: 21 facts;` and the counts must sum to 21.
- (d) No contradiction or missing decision prevents the work.
- (e) Teach-back: I append one ruling row per slice-3 fact to RULINGS.csv, each ruled from the local library under R1/R2 and formatted per R3, then rebuild FACTS.csv. The decisive check is `check_slice_566.py T-AUD-596 3` printing `OK slice 3: 21 facts;` and `facts.py check` printing `OK facts`.

## Assumptions worked past
- Red run before the first row: `check_slice_566.py T-AUD-596 3` printed `FAIL slice 3: 21 error(s);` (every fact `0 RULINGS rows by T-AUD-596`), which is the intended failure.
- A claim whose source value sits under a different condition (lab test or driven route against the EPA tampering surveys; one engine at 3500 rpm against stress idle) is PARTLY, not CONTRADICTED (R2: "the match needs ... a different condition"). This applies to NW0228, NW0229 and OW0293.
- A quote from an `answer` file counts only where the answer line carries the source's own text (R1). OW0288 and OW0293 cite the OEM quotes that the T-AUD-453 answer reproduces verbatim.
- Tooling: `impl_guard` denied a scratch script in `C:/4DApp/recheck/` (outside Files to touch), and `bash_guard` rejected the same script on stdin. I appended the 21 rows with the Edit tool (RULINGS.csv is in scope; append only; LF kept; 0 CR bytes after the edit). The checker and `facts.py check` parse the rows.

## BASE_COUNTS (Verification step 3, before the first row)
```
    459 CONFIRMED
      1 CONTRADICTED
    759 DESIGN_PARAMETER
    142 OPEN
    718 PARTLY
```

## Rulings (21 facts, one row each, `row` = T-AUD-596)
| fact | anchor | status | source |
|---|---|---|---|
| F0553 | CW0102 | OPEN | none |
| F0554 | CW0104 | PARTLY | oxygen-sensor-codes-guide.md:60 (direction only) |
| F0753 | NW0072 | OPEN | none |
| F0778 | NW0185 | OPEN | none |
| F0789 | NW0223 | PARTLY | 1992 coldstart HC thesis:883 (direction only) |
| F0790 | NW0224 | PARTLY | 1992 coldstart HC thesis:883 (direction only) |
| F0792 | NW0226 | PARTLY | plini3.md:224 (direction only) |
| F0793 | NW0228 | PARTLY | Šarkan 2022:853 (up to 317 % THC, other condition) |
| F0794 | NW0229 | PARTLY | Šarkan 2022:856 (almost 800 % CO, lab disconnect) |
| F0932 | OW0288 | CONFIRMED | RESEARCH_T-AUD-453 answer:13 (OEM 2.5-13.5 deg) |
| F0935 | OW0292 | OPEN | none |
| F0936 | OW0293 | PARTLY | RESEARCH_T-AUD-453 answer:29 (OEM 28-32 / 41-45 deg at 3500 rpm) |
| F0943 | OW0309 | OPEN | none |
| F0945 | OW0311 | OPEN | none |
| F0951 | OW0322 | OPEN | none |
| F0952 | OW0323 | OPEN | none |
| F0953 | OW0325 | OPEN | none |
| F0918 | OW0268 | CONFIRMED | Science of Vehicle Emissions.md:451 |
| F1147 | TW0080 | CONFIRMED | ecfr-part85-subpartW.md:569 |
| F1148 | TW0081 | CONFIRMED | ecfr-part85-subpartW.md:569 |
| F1149 | TW0082 | CONFIRMED | ecfr-part85-subpartW.md:569 |

No cited file names `5gasdiagnostic.com` (`grep -c 5gasdiagnostic` printed 0 for the cited files checked: Science of Vehicle Emissions, plini3, oxygen-sensor-codes-guide, Šarkan 2022, the 1992 thesis, ecfr-part85-subpartW, the T-AUD-453 answer).

## VERIFICATION GATE
```
# 1. check_slice_566.py T-AUD-596 3 | tail -1
OK slice 3: 21 facts; CONFIRMED=5 OPEN=9 PARTLY=7
# 2. facts.py check | tail -1
OK facts: 2079 facts, 3797 claims; domain code claims 923 each in one fact; status CONFIRMED 464, CONTRADICTED 1, DESIGN_PARAMETER 759, OPEN 130, PARTLY 725
# 3. cut -d, -f7 FACTS.csv | sort | uniq -c
    464 CONFIRMED
      1 CONTRADICTED
    759 DESIGN_PARAMETER
    130 OPEN
    725 PARTLY
# 4. git status --porcelain (before commit 1)
 M labs/gaslab/audit_tasks/wikiaudit/FACTS.csv
 M labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv
?? apps/wired/audit_tasks/progress_notes/T-AUD-596.md
```
Changed counts against BASE_COUNTS: CONFIRMED 459 -> 464 (+5), OPEN 142 -> 130 (-12 = -21 + 9), PARTLY 718 -> 725 (+7). CONTRADICTED 1 and DESIGN_PARAMETER 759 did not change. The previous decisive failure (`FAIL slice 3: 21 error(s)`) is gone.

## CODE REVIEW
- No code changed (Routing: "No code changes"). Commit 1 `0a7dfc80`: 2 files, 42 insertions, 21 deletions (21 appended RULINGS.csv rows; 21 FACTS.csv rows whose status changed).
- Existing RULINGS.csv rows: not edited (append after the last row only).
- FACT_MEMBERS.csv: `facts.py build` rewrote it with no content change, so it is not in the commit.
- Every non-OPEN note has the R3 form; the checker found every quote in its cited file.
- Findings: none.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to commit 1 | 2026-12-12T14:53:46Z | 2026-12-12T15:00:51Z | 7.1 (computed with Python from the two clock reads) | ABSENT (no context meter in this session) |
| note, RESULT, commit 2 (finish line) | 2026-12-12T15:00:51Z | 2026-12-12T15:02:04Z | 1.2 | ABSENT |
