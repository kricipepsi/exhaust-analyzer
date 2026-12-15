# T-AUD-948 — viability S11 (27 candidate cases) — progress note

Task: `repo/apps/wired/audit_tasks/T-AUD-948_viability_s11_948(2).md` (plan: NONE). Branch
`audit-T-AUD-fixes-20261211`, `BASE` = `2a8b5b6a`.

## Readiness

- (a) Starting state matches. `git status --porcelain` printed nothing; branch `audit-T-AUD-fixes-20261211`;
  `git rev-parse --short HEAD` = `2a8b5b6a`. Preconditions printed only `checked`.
- (b) The test fails for the intended reason. Verification step 2 at base: `S11.md missing`, exit 1. Step 1 at base
  prints `candidate slice: check_case runs on S11.csv in step 3`.
- (c) Independent decisive value. A python scan of `cases_petrol.html` lines 539-2348 (not `check_case.py`) finds 12
  "Representative Test Cases" tables (lines 584, 661, 734, 798, 875, 947, 1006, 1078, 1145, 1204, 1269, 1326), and 0
  of their header rows has an RPM or ECT column. The other 15 S11 cards have no value table. This agrees with
  `check_case.py` on the scratch draft: `O_REQUIRED=FAIL (missing: rpm, ect)` on 12 of 12 drafted rows. No card
  gives a state or a confidence band; only P_100 (line 575, `Confidence 0.95`) and P_005 (line 942,
  `Confidence 0.75`) give one point value.
- (d) No contradiction prevents the work. The mismatch in the Verification step 3 text is recorded under A4.
- (e) Teach-back. Deliverable: `slices/S11.md` with one VIABLE/FIX/DROP line for each of the 27 R1 ids, each reason
  citing a check value, a ruling or a `file:line`, and `slices/S11.csv` with the v7 row of each VIABLE or FIX case.
  Decisive check: `check_slice.py 11` prints `verdicts 27/27 missing 0 dup 0 extra 0` and `csv bad 0`.

## Assumptions worked past

- A1. Candidates have no v6 row, so R3 step 2 ran on a scratch draft:
  `C:/4DApp/recheck/T-AUD-948/draft.py` writes `draft.csv` (outside the clone). Each of the 12 cards with a value
  table gets the first petrol row of that table (gas, λ, STFT→`stft_b1`, LTFT→`ltft_b1`, DTC). The E85 rows of P_100
  (TC004, TC019; line 588, 592) are non-petrol and were skipped, so P_100 uses TC007 (E0, line 589). The 15 cards
  with no value table get a row with only the id and a draft family, so their checks print ABSENT. The draft family
  and top fault are my reading of the card, used only to compute the ruling triggers (`gen_case_table.py` on
  `draft.csv`). They are not v7 values.
- A2. `rulings` in `S11.md`: for the 12 drafted rows, the `gen_case_table.py` triggers on the draft. For the 15 cards
  with no values I wrote `none`. Their triggers (841, 932, 811, and 809 on a draft catalyst family) fire only
  because every value column of the draft is blank, so they say nothing about the card.
- A3. A gas-only row (trims left out so that T-AUD-845 does not reject the frame) was considered and rejected. It
  drops document values (trims and DTC; fuel_delivery_lean line 1038 and maf_under line 1236 need them in their
  logic), and the row would still have a blank ECT. T-AUD-841 then reads the engine as cold, and with blank
  `fuel_status` (T-AUD-811, open loop) the T-AUD-831 cold open-loop path applies. No card decides the expected
  answer for that path. The card's own context is warm idle, and no source states an ECT, so a FIX cannot add one.
- A4. Verification step 3 says "no output when the slice ... holds only the header". The command still runs on a
  header-only file (`test -s` is true) and prints `0` and `exit 0`. I report that output as it is (as T-AUD-938 A4).
- A5. R3 step 1 search: the source of every S11 id is named by SPEC (f) and each card was found by its
  `<span class="case-id">` line in `library/cases/cases_petrol.html` (`grep -n`). SPEC (f) records 6 byte-identical
  copies elsewhere on `D:`; the line numbers cite the `library/cases/` copy.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to readiness | 2026-12-15T13:49:12Z | 2026-12-15T13:51:54Z | 3 | ABSENT |
| verdicts, commit 1, verification, note | 2026-12-15T13:51:54Z | 2026-12-15T13:53:51Z | 2 | ABSENT |
| total (expected 40, stop rule 60) | 2026-12-15T13:49:12Z | 2026-12-15T13:53:51Z | 5 | ABSENT |

Minutes are from `date -u` stamps, computed with python and rounded to whole minutes. The readings look short for the
reads done, but I record them as read. Context use is not shown to me, so it is `ABSENT`.

## Verdicts

0 VIABLE, 0 FIX, 27 DROP (`slices/S11.md`). `slices/S11.csv` holds only the header (69 v6 columns + 6 SPEC (a)
columns = 75), byte-identical to the `S01.csv` header (`cmp`). Commit 1: `563bdf89`.

## VERIFICATION GATE

Run from `C:/4DApp/repo` after the files were written (commit 1 holds the same bytes).
- Step 1: `candidate slice: check_case runs on S11.csv in step 3` (base and after).
- Step 2: `verdicts 27/27 missing 0 dup 0 extra 0`, `csv bad 0`, exit 0. The base failure (`S11.md missing`, exit 1)
  is gone.
- Step 3: `0`, `exit 0`. The CSV has no data row (note A4).
- Step 4: before the commits, `?? progress_notes/T-AUD-948.md`, `?? testcsv_v7/slices/S11.csv`,
  `?? testcsv_v7/slices/S11.md`, and nothing else. The RESULT re-runs step 4 after commit 2.

## CODE REVIEW

No code changed. Self-review of the deliverables:
- Each S11.md line has a verdict, `source_path` with the card's `case-id` line, the SPEC (f) trust class, the ruling
  ids (note A2) and a reason that cites a check value, a ruling or a `file:line`.
- No engine run is cited. The checks come from `check_case.py` on a scratch draft that holds only card values.
- Risk: DROP for all 27 removes the S11 candidates from v7. That follows the Context rule (keep a wrong expected value
  out of v7). LIB-P_005 is the case nearest to viable (U and R only); its line says what would reopen it.

## Finish-line addendum

- A6. Cowork commit `91c52be6` ("SPEC (g) R-IDLE; slice tasks 941-955 (not 948) regenerated") landed on the branch
  between BASE `2a8b5b6a` and commit 1, so `git log 2a8b5b6a..HEAD` also lists it. It is not mine. My commits are
  `563bdf89` and `d1587095` (and the addendum commit), and `git show --stat` names only my four paths. R-IDLE sets `rpm`
  from the case's `vin_idle_rpm_low` as a FIX. S11 candidates have no v6 row and their cards give no VIN data
  (`grep -c vin_idle_rpm_low cases_petrol.html` = 0), so R-IDLE gives no rpm here. It does not touch the missing ECT
  or reason U. No verdict changes. `check_slice.py 11` re-run on the new SPEC: `verdicts 27/27 missing 0 dup 0 extra 0`,
  `csv bad 0`, exit 0.
