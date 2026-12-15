# T-AUD-961 progress note — re-audit S04 under SPEC (g) (28 v6 cases, YAML-PDF_HI_005 .. CSV-118)

## Readiness

- (a) Starting state matches. `cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD`
  printed no status line, `audit-T-AUD-fixes-20261211`, `bbef9067` (BASE). Preconditions printed `checked` only.
- (b) Base state is the intended one. This is a re-audit, so the base passes by design (task: "base: the first
  audit's counts"). Step 1 printed 28 check lines and `28`. Step 2 printed `verdicts 28/28 missing 0 dup 0 extra 0` and
  `csv bad 0` (exit 0). Step 3 printed `0`, `exit 0` (header-only S04.csv from T-AUD-941, `c602b189`).
- (c) Independent expected value. R1 and the SPEC (e) `- **S04**` line hold the same 28 ids. I derived each verdict
  again from my own source search and the step-1 checks (below), and I did not start from the T-AUD-941 table. Result:
  28 DROP, so step 2 must stay `verdicts 28/28 ...`, `csv bad 0`, and step 3 must print `0`, `exit 0`. A script
  compared all 28 `rulings` cells of S04.md with the SPEC (d) rows: 28 `OK`.
- (d) No contradiction prevents work. SPEC (g) (R-IDLE, R-STATE, R-OBD-PARTIAL, R-WIKI) was in SPEC.md at BASE
  (`ce228a9d`). T-AUD-941 applied it during its session (its note, assumption 1a). The task asks for a whole rewrite
  that keeps every verdict (g) does not change.
- (e) Teach-back. I rewrite S04.md (one VIABLE/FIX/DROP line per R1 id, decided from a case document and the (c)/(g)
  rulings, never the engine) and S04.csv (the v7 row of each VIABLE or FIX case, else the header only). The decisive
  check is `check_slice.py 04` printing `verdicts 28/28 missing 0 dup 0 extra 0` and `csv bad 0`, and step 3 printing
  the CSV row count with `exit 0`.

## Assumptions worked past

1. **A rule file or transcript is not a case document.** `casesextra/diagnosingecu fault.md` (not mapped in SPEC
   (f)) is an assistant chat transcript. It gives rule `TIM_001` "ECU Misfire Blindness (CKP Logic)" (`:851-869`: HC
   > 300, O2 > 3.0, CO2 drop > 2.0, misfire_count_total 0) and rule `GST_001` "Ghost Misfire (ECU Hallucination)"
   (`:930-949`: λ 0.99-1.01, CO2 > 14.5, HC < 30, O2 < 0.5, misfire_count_total > 50, DTC P0300). These match the
   concepts of CSV-105/106 and CSV-107/108. I class it `own-wiki-derived`: its 10 URLs (`:2017-2071`) are software
   sites (testgrid, medium, stackoverflow, arxiv), none of them automotive. It states no case values. In both rules
   the deciding evidence is the OBD misfire counter, and v6 has no misfire-count column. With no rpm source in the
   document, SPEC (g) R-OBD-PARTIAL applies: the fault cannot be told from the gases alone, so the verdict is DROP.
   T-AUD-941 did not find this file. The verdicts do not change.
2. **Same gas under another fault is a contradiction, not a source.** `casesextra/additionalcases.cvs:38` (EXT-237,
   own-wiki-derived) has exactly the CSV-108 idle gas (CO 0.04, CO2 15.5, HC 6, O2 0.1) but labels it
   `ECU_Misfire_Blindness_CKP_Reluctor_Ring` ("gas misfire visible"). CSV-108 is `Misfire_Ghost`. T-AUD-941 cited
   EXT-228 for CSV-108. EXT-237's own text contradicts its HC 6 (RESULT Findings).
3. **The Viability Assessment Report is context, not a case.** `casesextra/Test Suite Viability Assessment Report.md:65-69`
   names CSV-105/106 and gives a generic misfire band: HC > 500 ppm, O2 > 3 %. CSV-105 (HC 450) and CSV-106 (HC 380)
   are outside that band. The report has no case values and no expected answer.
4. **S04.csv is rewritten byte-identical.** With 0 VIABLE and 0 FIX it holds only the 75-column header. Rewriting it
   gives no diff, so commit 1 holds S04.md only.
5. **A primary range card does not decide a high-idle row stored in idle columns.** After commit 1 I compared the
   accepted S01-S03 gas-only healthy FIXes (CSV-001, YAML-TC1, YAML-CSV1/5). Each of them has a document that states
   the case's own values, with `cases_petrol.html:554` (Healthy Engine) as the second source. YAML-PDF_HI_005 meets all
   five terms of that card logic (λ 1.001, CO 0.01, CO2 14.8, HC 15, O2 0.3). But the logic is on `low_idle.*`, and
   `TestSuite/DTC/DtcDoc2_prepped.md:197-199` calls YAML-PDF_HI_001..010 high-idle (2500 rpm) profiles. Also no
   document holds the HI_005 value set (numeric scan). In doubt, I kept DROP, as the accepted S03 verdicts for
   YAML-PDF_HI_001/002 did. The card is its own v7 case (LIB-P_100, S11). YAML-PDF_HI_010 fails the card (O2 0.5 is
   not < 0.5; NOx 300 is outside 20-80). Commit `bc7fca6a` adds these reasons. If Cowork rules that the card alone
   decides a row's gases, HI_005 becomes a FIX: `expected_state` → `no_fault` (R-STATE), source
   `cases_petrol.html:554`, primary-cited.

## Search (R3 step 1)

Roots `D:/4DLab/TestSuite`, `D:/4DLab/library`, `D:/4DLab/ARCHIVE/2026-06-06_v2restructure/casesextra` (CE);
`grep -rlF --exclude='*.csv*' --exclude='*.db' --exclude-dir='.venv*'`.

- ids `PDF_HI_005..010`, `PDF_4G_0`, `CSV-101/105/109/113/117/118`: only `TestSuite/DTC/DtcDoc2_prepped.md:127`, `CE/Vol6.md`
  (era tables), `TestSuite/MASTER_RECON_REPORT.md:35-36` (a reconcile log: HI_007/008 family `invalid_input` →
  `no_fault`) and the Viability Report (assumption 3).
- the 12 YAML-PDF description phrases: one hit, `CE/cases2.md:748` "Faulty Catalytic Converter" (a 5 % differential
  line in an app-flow sketch, not a case).
- origin file of the `YAML-` prefix: `library/various/gas_lab_dataset.yaml` is a rule/schema file citing the wiki
  (`:48`), with no case.
- numeric scan `C:/4DApp/recheck/T-AUD-961/scan.py` (HC, CO, CO2, O2 of each case in one window, all md/txt/html/cvs/
  yaml/json under the roots). Window 1 line: YAML-PDF_4G_02 = `GAS-EAL-001` (`TestSuite/gaslab_suite_AUDIT.md:27`,
  `TestSuite/OBD/TestTableOBD.cvs:8`), YAML-PDF_4G_05 = the `DtcDoc2_prepped.md:127` range line, CSV-108 = EXT-237.
  Window 4 lines: the other hits join adjacent rows of other cases (`era*`, `EXT-2*`), no one row holds the case.
  Window 12: noise of the same kind.
- fault-id names (`Physical_Single`, `Physical_Multi`, `Lean_High_RPM`, `EGR_Stuck_Open`, `Cam_Timing_Retard`): only
  other cases with other values (`era1_001` HC 1950, `era1_011` HC 650, `EXT-209` CO 0.5 vs CSV-116 CO 1.2, `EXT-211` HC 1800).

## Check results (R3 step 2, Verification step 1)

The same as T-AUD-941: G_VALIDITY=FAIL on YAML-PDF_HI_008 (13.65) and YAML-PDF_4G_04 (13.99); G_LAMBDA=FAIL on
YAML-PDF_HI_007 (1.221 vs 1.052) and YAML-PDF_HI_008 (1.238 vs 1.040); C_NOFAULT=FAIL on HI_007 and HI_008, PASS on
HI_005 and HI_010; O_REQUIRED=FAIL (missing: rpm) on all 18 CSV-1xx; G_RANGE=PASS on all 28 (no G_RANGE=FAIL on a
`no_fault` case).

## Wiki checks (R3 step 3)

Re-read at BASE: `labs/gaslab/wiki/04_inter_gas_grammar_validity_gates.md:48-51` (< 14.0 INVALID), `:129`
(EXHAUST_AIR_LEAK needs CO + CO2 below about 15 %; a sum above 16 % is no leak flag), `:225` (CO + CO2 about 15 % →
RICH_MISFIRE). `CE/Vol7.md:166-177` GAS-EAL-001 = the YAML-PDF_4G_02 gas.

## Decision

28 DROP, 0 VIABLE, 0 FIX. No verdict changes from T-AUD-941. The reasons for CSV-105..108 now cite the transcript
rules and R-OBD-PARTIAL, and CSV-108 cites EXT-237. The reasons for YAML-PDF_HI_005/010 now cite the Healthy Engine
card (assumption 5).

## VERIFICATION GATE

Run in Git Bash from `C:/4DApp/repo` after commit 1 (`541dd5e6`), and again after the follow-up S04.md commit (`bc7fca6a`): the same output both times.

| step | expected after | printed | verdict |
|---|---|---|---|
| 1 | the slice check lines, then `28` | 28 lines, YAML-PDF_HI_005 .. CSV-118 in R1 order, then `28`; the same at base | PASS |
| 2 | `verdicts 28/28 missing 0 dup 0 extra 0`, `csv bad 0` | the same two lines, exit 0 (also at base: a re-audit) | PASS |
| 3 | the CSV data-row count, then `exit 0` | `0`, `exit 0` (header-only S04.csv, B87) | PASS |
| 4 | no line for this row's files after its commits | after commit 1: only `?? .../progress_notes/T-AUD-961.md` (commit 2 adds it and the RESULT); no other line | PASS after commit 2 (RESULT) |

Absence of the decisive failure: no S04 id is missing, duplicated or extra, and the CSV has no row with a DROP verdict
(`csv bad 0`).

## CODE REVIEW

- No code changed. Commits `541dd5e6` and `bc7fca6a` change S04.md only: the header paragraph (R-IDLE, R-STATE, R-OBD-PARTIAL, R-WIKI as
  applied; the wider search) and the reasons of CSV-105..108 and YAML-PDF_HI_005/010. The other 22 lines are byte-identical to T-AUD-941.
- S04.csv was rewritten from the v6 header (69 columns) plus the 6 SPEC (a) columns: 75 columns, UTF-8, no BOM, LF,
  header only. It is byte-identical to the committed file, so git records no change.
- The `rulings` cell of every line equals its SPEC (d) row (script: 28 `OK`).
- I re-read every cited `file:line` in this session (`grep -n` on the cited anchors). Two citations in my first draft
  were wrong and I corrected them before commit 1: the report band is at `:69`, and `GST_001` is at `:930-949`. Before `bc7fca6a` I corrected the collision-rule line to `:127`.
- No engine was run. The scan script is under `C:/4DApp/recheck/T-AUD-961/`, outside the clone.

## Time

Clock: `date -u +%FT%TZ`; minutes from the timestamps (whole minutes, floor). Tripwire 60 min, not reached.

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to readiness | 2026-12-15T14:56:12Z | 2026-12-15T15:04:28Z | 8 | ABSENT (no percentage readout in this session) |
| edits, verification, commit 1 | 2026-12-15T15:04:28Z | 2026-12-15T15:06:00Z | 1 | ABSENT |
| sibling-precedent check, S04 follow-up commit, note, RESULT, commit 2 | 2026-12-15T15:06:00Z | 2026-12-15T15:08:42Z | 2 | ABSENT |
| total | 2026-12-15T14:56:12Z | 2026-12-15T15:08:42Z | 12 | ABSENT |
