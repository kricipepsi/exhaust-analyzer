# T-AUD-598 progress note: slice 5 of the T-AUD-566 OPEN anchors

## Readiness

- (a) Starting state matches: `git status --porcelain` empty; branch `audit-T-AUD-fixes-20261211` (HEAD b4675b15);
  RULINGS.csv header `anchor,status,fix_value,dispute,row,note` (P1); `21 anchors in 21 facts` (P0). Preconditions
  print `checked`, no `MISSING`.
- (b) Test fails for the intended reason: no RULINGS.csv row has `row` = `T-AUD-598`, so `check_slice_566.py T-AUD-598 5`
  can only report 21 facts with 0 rows each until the rows exist.
- (c) Decisive expected value: 21 facts in slice 5 (derived from the slice CSV in First action), one row each, so step 1
  must print `OK slice 5: 21 facts;` with counts that sum to 21.
- (d) No contradiction or missing decision blocks the work.
- (e) Teach-back: append one RULINGS.csv row per slice-5 fact (first anchor in the slice file), ruled from the local
  library per R1/R2, then rebuild FACTS.csv with `facts.py build`. The decisive checks are `check_slice_566.py T-AUD-598 5`
  printing `OK slice 5: 21 facts;` and `facts.py check` printing `OK facts`.

## Assumptions worked past

- The slice file has exactly one anchor per fact, so "the fact's first anchor" is the only anchor.
- `research/answers/RESEARCH_T-AUD-413b_20261210.answer.md` quotes Larry Carley on valve stem seals and HC, but the file
  names `5gasdiagnostic.com` (works cited 3), so under R1 it never counts. The same author's own page text in
  `research/answers/aa1car.md` (no `5gasdiagnostic.com`) is cited instead.
- `research/answers/aa1car.md` is class `answer`, but the file is the scraped AA1Car page, so line 81 holds the source's
  own text (R1).
- F1720 (NOx < 30, COOLANT_LEAK_INTERNAL): Hassan 2017 says injecting water into the combustion chamber reduces NOx.
  That is a different condition (deliberate water injection, not a coolant leak), so the ruling is PARTLY, direction only.

## BASE_COUNTS (Verification step 3, before the first row)

```
    466 CONFIRMED
      1 CONTRADICTED
    759 DESIGN_PARAMETER
    119 OPEN
    734 PARTLY
```

## Rulings (21 facts, one row each, `row` = T-AUD-598)

| fact | anchor | claim | status | source |
|---|---|---|---|---|
| F1707 | W0627 | O2 2.1 % vol, head-gasket oil breach, 2500 rpm | OPEN | - |
| F1708 | W0628 | NOx 38 ppm, head-gasket oil breach, 2500 rpm | OPEN | - |
| F1709 | W0629 | lambda 1.055, head-gasket oil breach, 2500 rpm | OPEN | - |
| F1711 | W0631 | CO 0.07 % vol, turbo seals, idle | OPEN | - |
| F1712 | W0632 | lambda 1.000, turbo seals, idle | OPEN | - |
| F1713 | W0633 | HC 130 ppm, turbo seals, 2500 rpm | OPEN | - |
| F1714 | W0634 | lambda 1.002, turbo seals, 2500 rpm | OPEN | - |
| F1715 | W0642 | lambda 0.96→1.0, WORN_VALVE_SEALS, idle to 2500 | OPEN | - |
| F1717 | W0653 | fuel trims ~0 %, turbo-seal POA, 2500 rpm | OPEN | - |
| F1719 | W0657 | O2 > 2 % vol, COOLANT_LEAK_INTERNAL, idle | OPEN | - |
| F1720 | W0658 | NOx < 30 ppm, COOLANT_LEAK_INTERNAL | PARTLY | Hassan 2017 paper :66 (water injection lowers NOx) |
| F1721 | W0662 | CO ~0 % vol, turbo-seal POA | OPEN | - |
| F1670 | W0576 | O2 < 0.5 % vol, WORN_VALVE_SEALS, idle | OPEN | - |
| F1671 | W0577 | lambda 0.95–0.97, WORN_VALVE_SEALS, idle | OPEN | - |
| F1672 | W0578 | fuel trims ± 8 %, WORN_VALVE_SEALS, idle | OPEN | - |
| F1687 | W0607 | HC 380 ppm, worn rings, 2500 rpm | PARTLY | Toyota 4/5-gas course :88 (blowby/worn rings → high HC) |
| F1688 | W0608 | CO 0.85 % vol, worn rings, 2500 rpm | OPEN | - |
| F1689 | W0609 | lambda 0.985, worn rings, 2500 rpm | OPEN | - |
| F1690 | W0610 | HC 450 ppm, valve-stem seals, idle | PARTLY | AA1Car page :81 (oil past valve guide seals → HC failures) |
| F1691 | W0611 | CO 0.95 % vol, valve-stem seals, idle | OPEN | - |
| F1692 | W0612 | lambda 0.96, valve-stem seals, idle | OPEN | - |

No CONTRADICTED row: no library source gives an opposite direction or a separate band for any slice-5 fact.

## VERIFICATION GATE

```
$ cd C:/4DApp/repo/labs/gaslab/audit_tasks/wikiaudit; PY=C:/4DApp/.venv/Scripts/python.exe
$ $PY -I facts/facts.py build | tail -3
wrote FACTS.csv and FACT_MEMBERS.csv
OK facts: 2079 facts, 3797 claims; domain code claims 923 each in one fact; status CONFIRMED 466, CONTRADICTED 1, DESIGN_PARAMETER 759, OPEN 116, PARTLY 737
# 1.
OK slice 5: 21 facts; OPEN=18 PARTLY=3
# 2.
OK facts: 2079 facts, 3797 claims; domain code claims 923 each in one fact; status CONFIRMED 466, CONTRADICTED 1, DESIGN_PARAMETER 759, OPEN 116, PARTLY 737
# 3.
    466 CONFIRMED
      1 CONTRADICTED
    759 DESIGN_PARAMETER
    116 OPEN
    737 PARTLY
      1 status
# 4. (before commit 1)
 M labs/gaslab/audit_tasks/wikiaudit/FACTS.csv
 M labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv
?? apps/wired/audit_tasks/progress_notes/T-AUD-598.md
```

Changed counts against BASE_COUNTS: OPEN 119 → 116 (-3), PARTLY 734 → 737 (+3). CONFIRMED, CONTRADICTED and
DESIGN_PARAMETER unchanged. FACT_MEMBERS.csv was rewritten byte-identical (no diff).
Absence of the previous failure: before the rows, slice 5 had no T-AUD-598 row; now each of the 21 facts has exactly one.

## CODE REVIEW

- No code changed. The diff is 21 appended RULINGS.csv lines (append only, LF, Python `csv`) and the FACTS.csv rebuild
  (21 lines changed: the 21 slice-5 facts now carry the T-AUD-598 verdict).
- Each PARTLY quote was checked by `check_slice_566.py` to occur in the cited library file. None of the three cited
  files names `5gasdiagnostic.com` (`grep -c` = 0 each).
- Append script kept outside the clone: `C:/4DApp/recheck/T-AUD-598/append_rows.py`.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck, search, rows, verification, commit 1 | 2026-12-12T15:12:22Z | 2026-12-12T15:15:44Z | 3.4 | ABSENT |

The minutes are computed from `date -u` readings. They look short for the work done; the host clock may be coarse. Recorded as read.
