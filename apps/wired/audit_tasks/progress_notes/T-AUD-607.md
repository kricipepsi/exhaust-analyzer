# T-AUD-607 progress note (slice 8 of the OPEN anchors)

## Readiness
- (a) Starting state matches: `git status --porcelain` empty; branch `audit-T-AUD-fixes-20261211`; header `anchor,status,fix_value,dispute,row,note` (P1); `19 anchors in 16 facts` (P0). Preconditions print `checked`, no MISSING. HEAD `b9478dc8`.
- (b) Test fails for intended reason: before the rows, slice 8 facts have no T-AUD-607 ruling, so `check_slice_566.py T-AUD-607 8` cannot print OK (run below before the first row).
- (c) Decisive expected value, derived from the slice file: 16 facts, so 16 rows with `row`=T-AUD-607, one per fact, on the fact's first anchor; the check must print `OK slice 8: 16 facts;`.
- (d) No contradiction or missing decision prevents the work.
- (e) Teach-back: append one RULINGS.csv row per slice-8 fact, ruled from the local library per R1-R3, and rebuild FACTS.csv with `facts.py build`. The decisive check is Verification step 1 `OK slice 8: 16 facts;` with step 2 `OK facts`.

## Assumptions worked past
- CK1510 cites research/answers/aa1car.md:81 (class answer). The file is a capture of the aa1car.com page (its banner and nav are lines 1-5), so the line holds the source's own text, which R1 allows.
- One BMW query set serves all four BMW facts (F1404-F1407): the facts share the code scheme, and every query returned no code-scheme source.
- Where a fact has two anchors (F1405, F1406, F1695), the row is on the first anchor in the slice file (VK0125, VK0126, W0615), per R3.
- PARTLY over CONFIRMED for W0615: the source condition is a disconnected PCV hose, not a stuck-open PCV valve (R2: a different condition is PARTLY).
- Head-gasket facts (F0459-F0461) use the compression-loss chart row; the link from head gasket to compression loss is a second source (welcome-to-auto-care-experts.md:160), named in each note.

## BASE_COUNTS (Verification step 3, before the first row)
CONFIRMED 466, CONTRADICTED 6, DESIGN_PARAMETER 759, OPEN 93, PARTLY 755.
- Gate mismatch (soft): R3 lets `fix_value` be empty for a PARTLY row without a source value, but `facts.py check` prints `FAIL RULINGS.csv W0615: PARTLY needs fix_value`. I filled W0615's fix_value (my own uncommitted row) with `direction only: positive fuel trim at idle for a disconnected PCV hose, not a stuck-open PCV valve; no %`. No existing row was edited.

## Red check (before the first row)
`check_slice_566.py T-AUD-607 8 | tail -1` -> `FAIL slice 8: 16 error(s);` (each fact: `0 RULINGS rows by T-AUD-607, want 1`).

## Rulings (16 facts)
| fact | anchor | status | source |
|---|---|---|---|
| F0450 | CK1504 | PARTLY | smog-tech 5-gas chart, rich mixture row (line 244), NOx some-large decrease |
| F0451 | CK1505 | PARTLY | PID guide line 200: leaking purge valve gives lower than normal STFT/LTFT (rich) |
| F0452 | CK1506 | OPEN | no source |
| F0456 | CK1510 | PARTLY | aa1car.md:81: oil burning raises HC |
| F0457 | CK1511 | PARTLY | smog-tech line 76: fuel-in-oil via PCV gives rich mixture (CO up) |
| F0458 | CK1512 | PARTLY | smog-tech chart, compression loss row (line 234), NOx some-large decrease |
| F0459 | CK1513 | PARTLY | compression loss row: HC some-large increase |
| F0460 | CK1514 | PARTLY | compression loss row: CO some decrease |
| F0461 | CK1515 | PARTLY | compression loss row: NOx some-large decrease |
| F0462 | CK1516 | PARTLY | Huang 2022 Table 1 line 68: HC +49 % for LPG main fuel supply line fault |
| F0463 | CK1519 | PARTLY | same row: fuel consumption +8 % (LPG main fuel supply line) |
| F1404-F1407 | VK0124, VK0125, VK0126, VK0127 | OPEN | no BMW code-scheme source |
| F1695 | W0615 | PARTLY | Eastern Manufacturing line 145: disconnected PCV hose at idle gives positive fuel trim |

## VERIFICATION GATE
1. `check_slice_566.py T-AUD-607 8 | tail -1` -> `OK slice 8: 16 facts; OPEN=5 PARTLY=11` (expected `OK slice 8: 16 facts;`; the previous `FAIL slice 8: 16 error(s);` is gone).
2. `facts.py check | tail -1` -> `OK facts: 2079 facts, 3797 claims; domain code claims 923 each in one fact; status CONFIRMED 466, CONTRADICTED 6, DESIGN_PARAMETER 759, OPEN 82, PARTLY 766` (the earlier `FAIL RULINGS.csv W0615: PARTLY needs fix_value` is gone).
3. `cut -d, -f7 FACTS.csv | sort | uniq -c` -> CONFIRMED 466, CONTRADICTED 6, DESIGN_PARAMETER 759, OPEN 82, PARTLY 766. Changed from BASE_COUNTS: OPEN 93 -> 82 (-11), PARTLY 755 -> 766 (+11). The 5 OPEN rows keep their facts OPEN.
4. `git status --porcelain` after commit 1 -> only `?? apps/wired/audit_tasks/progress_notes/T-AUD-607.md` (committed in commit 2). No parallel-row lines.

## CODE REVIEW
- No code changed. Diff of commit 1: RULINGS.csv +16 lines, 0 lines removed (`git diff RULINGS.csv | grep -c '^-[^-]'` -> 0); FACTS.csv 16 rows rewritten by `facts.py build`; FACT_MEMBERS.csv unchanged by the build.
- Line ending: RULINGS.csv is LF; the rows were written with `csv.writer(lineterminator='\n')`.
- Every non-OPEN note has a `C:/4DApp/library/<path>:<line>` cite and a 15+ character quote that the checker found in the file. No cited file names `5gasdiagnostic.com` (`grep -c` -> 0 for each).

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| whole session (first action to finish) | 2026-12-12T17:25:25Z | 2026-12-12T17:29:06Z | 3 (measured by `date -u +%s` difference) | ABSENT |
