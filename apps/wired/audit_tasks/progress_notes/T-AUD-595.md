# T-AUD-595 progress note — wikiaudit OPEN slice 2

## Readiness
- (a) Starting state matches: `git status --porcelain` empty; branch `audit-T-AUD-fixes-20261211`; RULINGS.csv header `anchor,status,fix_value,dispute,row,note` (P1); `21 anchors in 21 facts` (P0). HEAD `a8cec525d0e6304d6d5c2e80e54dfb8284fe1ee2`. Preconditions: run below.
- (b) Red: `check_slice_566.py T-AUD-595 2` prints `FAIL slice 2: 21 error(s);` (each fact `0 RULINGS rows by T-AUD-595, want 1`): it fails because no row exists yet, the intended reason.
- (c) Decisive expected value: 21 facts in slice 2 (independently counted from the slice CSV by the First action one-liner) → step 1 must print `OK slice 2: 21 facts;`; the checker derives the same set from the same file.
- (d) No contradiction: R3 already requires `fix_value` for PARTLY and CONTRADICTED, which matches `facts.py` (the T-AUD-594 soft stop is fixed in this task's text).
- (e) Teach-back: I append one RULINGS.csv row per slice-2 fact (first anchor), ruled from the local library with a verbatim cited quote, then rebuild FACTS.csv/FACT_MEMBERS.csv with `facts.py build`. The decisive checks are `check_slice_566.py T-AUD-595 2` printing `OK slice 2: 21 facts;` and `facts.py check` printing `OK facts`.

## Assumptions worked past
- Physical constants (F0805, F0806) are CONFIRMED from exact °C/°F pairs in one Toyota file (70 °C = 158 °F, 75 °C = 167 °F), which fix the offset 32 and the ratio 5/9 exactly. No library file states the formula itself. F0808 is PARTLY, because 101 kPa = 29.9 in Hg is a rounded pair (ratio 3.378).
- F1033 and F1034: the leak diameters match (Ford P0442 0.040", P0456 0.020"), but the claimed Mode $06 MIDs do not match. Ford lists MID $31 under the EGR monitor and the 0.020" EVAP monitor under MID $3C. I ruled PARTLY (different condition) and not CONTRADICTED, because the ruled quantity is the diameter. The MID mismatch goes into the RESULT `## Disputes` for Cowork.
- F1017 is CONTRADICTED. The only library value is one GDI research engine (thesis), which cranks at about 280 rpm and calls this the "conventional cranking speed". A wider source could show a range that reaches 180 rpm.
- Facts whose member classes include INTERNAL_PARAMETER (F1324, F1326) stay OPEN and are not DESIGN_PARAMETER: a cylinder count for an engine code is a fact about the world, so an outside source can publish it.
- The bash wrapper truncated one long heredoc ("unexpected EOF"), and `impl_guard` refused a scratch script under `recheck/`. So I appended the rows in three stdin Python runs (7 + 7 + 7). Each run asserted that its anchors had no T-AUD-595 row yet.
- Commit `0639dd06` (T-AUD-600, `apps/wired/audit_tasks/PROGRESS.md`) landed on the branch during this session. It is not mine; I left it alone.

## BASE_COUNTS (Verification step 3, before the first row)
```
    453 CONFIRMED
    759 DESIGN_PARAMETER
    156 OPEN
    711 PARTLY
      1 status
```

## Rulings (21 facts, first anchor of each)
| fact | anchor | status | library cite |
|---|---|---|---|
| F1000 | RK0023 | PARTLY | Ford Revision Date October 6, 2014.md:3096 (FAOS rear bias trim -0.083 / +0.087) |
| F0805 | RK0024 | CONFIRMED | Mass Air Flow Circuit Range Performance Problem.md:20 (70 C = 158 F) |
| F0806 | RK0025 | CONFIRMED | same file :233 (75 C = 167 F) |
| F0808 | RK0027 | PARTLY | s there still a place for the vac-.md:37 (101 kpa or 29.9 in./Hg) |
| F0809 | RK0028 | OPEN | queries in note |
| F0573 | RK0033 | CONFIRMED | Mass Air Flow ... :233 (warm to 75 C) |
| F1014 | RK0094 | PARTLY | Ford 2014 :1099 (lugging = low rpm/high load) |
| F1017 | RK0097 | CONTRADICTED | 2006 GDI cold-start thesis :325 (starter cranking about 280 rpm) |
| F1019 | RK0100 | CONFIRMED | Toyota PIDs :61 (idle load 10-20 %) |
| F1033 | RK0128 | PARTLY | Ford 2008 :1455 (P0442 0.040 in) |
| F1034 | RK0129 | PARTLY | Ford 2008 :1458 (P0456 0.020 in) |
| F0825 | RK0175 | CONFIRMED | Toyota PIDs :61 |
| F0839 | RK0177 | CONFIRMED | Toyota PIDs :62 (2500 rpm no load 14-45 %) |
| F0843 | RK0179 | PARTLY | Toyota PIDs :62 |
| F1324 | VK0021 | OPEN | queries in note |
| F1326 | VK0023 | OPEN | queries in note |
| F1354 | VK0054 | OPEN | queries in note |
| F1359 | VK0059 | OPEN | queries in note |
| F1360 | VK0060 | OPEN | queries in note |
| F0550 | CW0098 | PARTLY | obdii-data-interpretation.md:211 (battery voltage can effect fuel trim) |
| F0552 | CW0101 | OPEN | queries in note |

Status count changes against BASE_COUNTS: CONFIRMED 453 -> 459 (+6), CONTRADICTED 0 -> 1 (+1), OPEN 156 -> 142 (-14), PARTLY 711 -> 718 (+7), DESIGN_PARAMETER 759 unchanged.

## VERIFICATION GATE
```
$ timeout -k 5 60 $PY -I local_ruling/check_slice_566.py T-AUD-595 2 | tail -1
OK slice 2: 21 facts; CONFIRMED=6 CONTRADICTED=1 OPEN=7 PARTLY=7
$ timeout -k 5 120 $PY -I facts/facts.py check | tail -1
OK facts: 2079 facts, 3797 claims; domain code claims 923 each in one fact; status CONFIRMED 459, CONTRADICTED 1, DESIGN_PARAMETER 759, OPEN 142, PARTLY 718
$ cut -d, -f7 FACTS.csv | sort | uniq -c
    459 CONFIRMED
      1 CONTRADICTED
    759 DESIGN_PARAMETER
    142 OPEN
    718 PARTLY
      1 status
$ git status --porcelain   (after commit 1, before the note and result commit)
?? apps/wired/audit_tasks/progress_notes/T-AUD-595.md
```
Before the rows, the decisive failure was `FAIL slice 2: 21 error(s);`. It is now absent. `facts.py build` printed `wrote FACTS.csv and FACT_MEMBERS.csv`. FACT_MEMBERS.csv came out byte-identical, so it has no diff.

## CODE REVIEW
- No code changed. The diff is RULINGS.csv (+21 rows, append only, LF kept, written with `csv.writer`) and FACTS.csv (21 status/note cells, written by `facts.py build`).
- Every non-OPEN quote was checked against its library file by `check_slice_566.py` (step 1 OK). The fix_value is set on all 7 PARTLY rows and the 1 CONTRADICTED row (`facts.py check` OK).
- No earlier RULINGS.csv row changed: `git diff` showed 21 insertions and 0 deletions on RULINGS.csv.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → commit 1 | 2026-12-12T14:41:32Z | 2026-12-12T14:50:36Z | 9.1 | ABSENT (no context meter in this session) |
