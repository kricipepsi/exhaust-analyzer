# T-AUD-950 progress note — viability S13 (VOL4-E15 .. VOL3-2.2)

## Readiness challenge

- (a) Starting state matches. First action: `git status --porcelain` printed nothing; branch
  `audit-T-AUD-fixes-20261211`; `BASE` = `7f028482`. Preconditions printed `checked` with no `MISSING` or `EXISTS` line.
- (b) The base fails for the intended reason: Verification step 2 on base prints `S13.md missing` (exit 1).
- (c) Decisive expected value, derived independently: the 27 R1 ids come from `Vol4.md` §15-§19, §21-§30 (lines
  376-516), the gas profiles Case 1-7 (lines 529-633) and `Vol3.md` Case 1.1-2.2 (lines 64-107). §15-§30 are
  crank-no-start freeze frames (heading `Vol4.md:255`, "30 most common non-start petrol vehicle cases") with no gas
  value and no live OBD frame; the profiles and Vol3 cases give signs and ranges only. So no case gives an input row
  that the (b) rule can fill: the expected count is 27 lines, 0 CSV rows, and step 3 prints `0` (header-only CSV,
  as T-AUD-960 recorded for its base). `check_case.py` on a scratch draft of the §15-§30 freeze-frame values must
  show `G_RANGE=ABSENT` and `O_REQUIRED` not PASS on every row.
- (d) No contradiction blocks the work. SPEC (g) binds over R3.4 where they differ (task R3.4 says so).
- (e) Teach-back: write `S13.md` with one verdict line per R1 id (VIABLE, FIX or DROP, with source, trust, rulings and
  a cited reason) and `S13.csv` with one v7 row per VIABLE or applied-FIX case, from document values only. Decisive
  check: `check_slice.py 13` prints `verdicts 27/27 missing 0 dup 0 extra 0` and `csv bad 0`, and step 3 prints the
  CSV data-row count with `exit 0`.

## Assumptions worked past

- A1. Scratch draft `C:/4DApp/recheck/T-AUD-950/draft.csv` holds the §15-§30 freeze-frame values as written in
  `Vol4.md` (`dtcs` `|`-joined as in v6, `ff_rpm`, `ff_ect`, `ff_map` in kPa, `ff_stft_b1`; `primary_symptom`
  `non_starter` from the heading at `Vol4.md:255`; `fuel_type` `petrol`). `check_case.py` and `gen_case_table.py`
  ran on it for the checks and the `rulings` of each line. It is evidence only and is not committed.
- A2. The seven gas profiles and the five Vol3 cases give no number that fills an input column (signs, ranges,
  thresholds), so no draft row exists for them; their `rulings` are `none`, as S11 did for its V lines.
- A3. A freeze frame is not a live reading (SPEC (g) R-IDLE: `ff_rpm` is never used for `rpm`), and no case gives a
  `vin_idle_rpm_low`, so R-IDLE gives no `rpm` for any case.
- A4. Two other copies of §15-§30 exist (`D:/4DLab/library/cases/NonStartCases.md:521`,
  `D:/4DLab/TestSuite/DTC/DtcDoc_prepped.md:608`; `grep -rlF` under the three R3 roots). They hold the same text and
  no gas value, so they do not add an input. The profile copies (`library/obd/OBDadd1.md`, `DtcDoc_prepped.md`) hold
  the same one-sided bounds as `Vol4.md:130-175`.
- A5. "Cold-start diagnosis" applies to VOL4-E17 and VOL4-E23 only, where the document names the cold start as the
  fault condition. The other cases crank at ECT 15-45 °C; that is not used as a drop reason.

## Verdicts

0 VIABLE, 0 FIX, 27 DROP (`grep -c '| DROP |' S13.md` = 27; `grep -c '| VIABLE |\|| FIX |'` = 0). Reasons: N (no gas
value, no live OBD frame) on the 15 VOL4-E cases, with K (T-AUD-831 cranking) on 13 of them and cold-start scope on
E17 and E23; V (no value table) on the 7 gas profiles and the 5 Vol3 cases, with P (OBD evidence decides) on 10 of
them. No `wiki-dispute`: the only gas numbers (HC 800-2000 misfire, post-cat CO > 0.8 %, HC > 2000 POA) overlap the
wiki bands (05:125, 05:133, 05:136, 06a:92).

## VERIFICATION GATE

Run from `C:/4DApp/repo` after commit `6ac4afed`:
- Step 1: `candidate slice: check_case runs on S13.csv in step 3` (base: the same).
- Step 2: `verdicts 27/27 missing 0 dup 0 extra 0`, `csv bad 0`, exit 0. Base: `S13.md missing`, exit 1 (absent now).
- Step 3: `0`, `exit 0`: `S13.csv` holds only the 75-column header (69 v6 + 6 SPEC (a)), as no case is VIABLE or FIX.
- Step 4: no line for this row's committed files. Other line: `?? apps/wired/audit_tasks/progress_notes/T-AUD-949.md`
  (parallel row T-AUD-949; left alone). This note and the RESULT go in commit 2.

## CODE REVIEW

No code changed. Review of the deliverables: every verdict line cites a `Vol4.md` or `Vol3.md` line, re-read with
`sed -n "<n>p"` (five cites corrected before commit 1: E22 446/447, E23 452-456/455, E24 464, E29 505, P5 153-154).
The E lines' `rulings` equal the `gen_case_table.py` output on the scratch draft. No engine run is cited.
Findings: none on code or wiki.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to finish | 2026-12-15T14:34:40Z | 2026-12-15T14:39:18Z | 4 (`date` arithmetic) | ABSENT |
