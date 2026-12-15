# T-AUD-941 progress note — viability S04 (28 v6 cases, YAML-PDF_HI_005 .. CSV-118)

## Readiness

- (a) Starting state matches. `cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD`
  printed no status line, `audit-T-AUD-fixes-20261211`, `91c52be6` (BASE). Preconditions printed `checked` only.
- (b) Base fails for the intended reason. Verification step 2 printed `S04.md missing` (exit 1). Step 1 printed 28
  check lines and `28`.
- (c) Independent expected value. From the S04 list of SPEC (e), step 2 must print `verdicts 28/28 missing 0 dup 0
  extra 0` and `csv bad 0`. I compared `grep '^- \*\*S04\*\*' SPEC.md` with R1 by `cmp`: identical, 28 ids. When every
  case is DROP, S04.csv holds only the header and step 3 prints nothing.
- (d) No contradiction prevents work. The soft points are under Assumptions worked past.
- (e) Teach-back. Write S04.md with one VIABLE/FIX/DROP line per R1 id, each decided from the case document and the
  SPEC (c) rulings (never the engine), and S04.csv with the v7 row of each VIABLE or FIX case. The decisive check is
  `check_slice.py 04` printing `verdicts 28/28 missing 0 dup 0 extra 0` and `csv bad 0`.

## Assumptions worked past

1. **"No source found" is DROP.** R3.4 makes a case DROP when "the document does not decide an expected field and no
   ruling does". With no document, no document decides the top fault, the family or the perception gap, and no (d)
   ruling sets them. This follows the S02 and S03 verdicts for the sibling ids (`slices/S02.md` PDF-HI-*/PDF-4G-*,
   `slices/S03.md` YAML-PDF_HI_001/002).
1a. **SPEC (g) changed during this session.** At the first Verification run (after the first S04 draft),
   `git status` showed `SPEC.md` modified in the working tree (not in BASE `91c52be6`): `git diff SPEC.md` adds
   R-STATE, R-OBD-PARTIAL and R-WIKI after R-IDLE. I applied them as binding. R-STATE says a missing state or band is
   "never a DROP reason". My first draft cited a common reason U (state and band not decided). I removed U and the band
   arguments, and I based every verdict on N (no case document). The verdicts did not change. R-OBD-PARTIAL needs a
   document; R-WIKI needs a primary-cited case document. Neither applies to a case with no document. The other new
   working-tree files (other slice rows, task files, PROGRESS.md) are not mine; I left them alone.
2. **R-IDLE needs a document.** SPEC (g) R-IDLE sets `rpm` = `vin_idle_rpm_low` only "when the case document
   describes an idle reading". The 18 CSV-1xx cases fail `O_REQUIRED` (missing rpm). None has a case document, so
   R-IDLE gives no FIX, even where `vin_idle_rpm_low` is set (CSV-101, 102, 103, 106, 108, 109, 110, 111, 115, 116,
   118).
3. **A nearest-fault card is not the case document.** SPEC (f) lists `cases_petrol.html` cards as candidates "not
   already in v6", with an S04 case as `overlap` (LIB-catalyst_failure → PDF-HI-006, LIB-P_005 → PDF-4G-03,
   LIB-fuel_delivery_lean → CSV-111). I read the three cards anyway. Each card contradicts the case value with a
   separate band (Wiki checks below), so none can serve as the source.
4. **Era tables are not case documents.** `CE/Vol6.md` and `TestSuite/DTC/DtcDoc2_prepped.md` name these ids in era
   classification tables, with no gas values and no expected answer.

## Search commands (R3 step 1)

Roots: `D:/4DLab/TestSuite`, `D:/4DLab/library`, `D:/4DLab/ARCHIVE/2026-06-06_v2restructure/casesextra` (`CE`).
`grep -rlF --exclude='*.csv*'` (also `--exclude='*.db'` and `.venv*` for phrase searches) for:

- ids: `PDF_HI_005`, `PDF_HI_010`, `PDF_4G_01`, `PDF_4G_05`, `CSV-101`, `CSV-113`, `CSV-118` → only
  `DTC/DtcDoc2_prepped.md:127,199,200,316` and `CE/Vol6.md:118-305` (era tables, assumption 4).
- v6 top faults: `Misfire_ECU_Blind`, `Misfire_Ghost`, `Vacuum_Leak_Idle_Only`, `Fuel_Delivery_Lean_High_RPM`,
  `Valve_Stem_Seals_SnapThrottle`, `ECU_Blind`, `SnapThrottle` → no hit. `EGR_Stuck_Open_Idle`, `Cam_Timing_Retard`,
  `Misfire_Physical_Single_Cylinder`, `Physical_Multi`, `Lean_High_RPM`, `Idle_Only` → `CE/ADDcasesforcvs.md`
  (`era1_001`, `era1_004`, `era1_011`, `era1_012`, `era2_020`...) and `CE/additionalcases.cvs` (`EXT-201`, `EXT-204`,
  `EXT-211`, `EXT-237`). These are other cases with other values (for example `era1_001` HC 1950 vs CSV-113 HC 1700;
  `EXT-211` HC 1800 vs CSV-114 HC 1850), so not the source.
- description phrases: `Perfect Modern Pass`, `Good Baseline Reference`, `Preconditioning`, `Dead Hole`,
  `Not Quite Misfire`, `Exhaust Leak / False Air`, `Engine Healthy`, `Catalyst Out`, `Regular Misfire`,
  `PCV vacuum hose`, `reluctor-ring`, `CKP tooth wear`, `Snap-throttle required`, `One-cylinder dead`, `NOx<80`,
  `NOx<15`, `HC>>1500`, `70 misfire counts` → no hit. `loose engine ground` → `EXT-228` only (HC 8 vs CSV-108 HC 6).
- high-idle PDF: files `TestSuite/High Idle Gas Readings for Faults*.{md,txt,pdf}`, `HighIdle.md`, `HighIdle1.md`. A
  scan of the `HC: / CO:` pairs in `CE/Vol7.md`, `HighIdle.md`, `HighIdle1.md` and `High Idle Gas Readings for
  Faults.md` against the 28 cases matched one case only: YAML-PDF_4G_02 = `GAS-EAL-001` (`CE/Vol7.md:166-177`,
  `HighIdle.md:345-348`), labelled exhaust air leak, not misfire.

## Check results (R3 step 2, base, Verification step 1)

- G_VALIDITY=FAIL: YAML-PDF_HI_008 (sum 13.65), YAML-PDF_4G_04 (sum 13.99).
- G_LAMBDA=FAIL: YAML-PDF_HI_007 (chem 1.221 vs 1.052), YAML-PDF_HI_008 (chem 1.238 vs 1.040).
- C_NOFAULT=FAIL: YAML-PDF_HI_007, YAML-PDF_HI_008. C_NOFAULT=PASS: YAML-PDF_HI_005, YAML-PDF_HI_010.
- O_REQUIRED=FAIL (missing: rpm): all 18 CSV-101 .. CSV-118.
- G_RANGE=PASS on all 28; no `G_RANGE=FAIL` on a `no_fault` case. O_RANGE=PASS on the 18 CSV cases.

## Wiki checks (R3 step 3)

- `labs/gaslab/wiki/04_inter_gas_grammar_validity_gates.md:48-51`: sum < 14.0 is INVALID (HI_008, 4G_04).
- 4G_02: CO + CO2 = 5.63 + 10.0 = 15.63 %. Wiki `04_...:129` gives EXHAUST_AIR_LEAK only with CO + CO2 below about
  15 %, and `04_...:225` gives RICH_MISFIRE near 15 %. Vol7 and `TestSuite/OBD/TestTableOBD.cvs:8` label the same gas
  EXHAUST_AIR_LEAK. The sources disagree; neither decides the v6 band 0.65-0.85 (Finding 1 of the RESULT).
- `library/cases/cases_petrol.html` cards (primary-cited) against the overlap cases:
  - Catalytic Converter Efficiency Failure: NOx > 1000, HC 200-400, CO 0.8-2.0. HI_006 has NOx 0, HC 110, CO 0.45:
    separate bands.
  - System Running Rich: HC 400-2000, O2 < 0.2, λ 0.85-0.92. 4G_03 has HC 85, O2 0.8, λ 0.9445: separate bands.
  - Fuel Delivery Problem (True Lean): HC 80-200. CSV-111 has HC 60 and CSV-112 has HC 75: separate band. The card
    says the fault "DOES NOT improve at high idle"; the v6 descriptions say "Idle perfect; 2500rpm lean" (CSV-111) and
    "lean only under load; idle stoich ok" (CSV-112), but the v6 idle values are lean (λ 1.13, 1.14).

## Decision

28 DROP, 0 VIABLE, 0 FIX. S04.csv holds only the v7 header.

## VERIFICATION GATE

| step | expected after | printed | verdict |
|---|---|---|---|
| 1 | the slice check lines, then `28` | 28 lines (YAML-PDF_HI_005 .. CSV-118), then `28`; the same at base | PASS |
| 2 | `verdicts 28/28 missing 0 dup 0 extra 0`, `csv bad 0` | the same two lines, exit 0. The base was `S04.md missing`, exit 1. Re-run after the R-STATE rewording: the same. | PASS |
| 3 | the CSV data-row count, then `exit 0` | `0`, `exit 0`. S04.csv is header-only; `test -s` is true for a header-only file, so the count line `0` prints. | PASS |
| 4 | no line for this row's files after its commits | after commit 1: `S04.md`/`S04.csv` gone from the list; this note is untracked until commit 2. The other lines are parallel rows and Cowork's work (RESULT, Pre-existing changes preserved). | see RESULT |

## CODE REVIEW

- No code changed. The deliverables are data and docs only.
- `S04.csv`: UTF-8, no BOM, LF, 75 columns (69 v6 in v6 order, built from the v6 header row, then the 6 SPEC (a)
  columns), header only. `cmp slices/S03.csv slices/S04.csv` printed nothing (identical header).
- `S04.md`: the table header row does not match `LINE_RE` of `check_slice.py` (its verdict cell is not a verdict), so
  it is not counted. 28 data lines, in R1 order. The `rulings` cell of each line is the SPEC (d) row of the case.
- Each value cited in a reason was read from the v6 row, the check output or the cited `file:line` in this session.
- Commit 1 (`c602b189`) holds exactly `S04.md` and `S04.csv` (`git diff --cached --name-only` before the commit).

## Time

Clock: `date -u +%FT%TZ`; minutes by `date -d` arithmetic (whole minutes, floor). Tripwire 60 min, not reached.

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to commit 1 | 2026-12-15T13:52:10Z | 2026-12-15T13:58:59Z | 6 | ABSENT (no percentage readout in this session) |
| finish (note, RESULT, commit 2) | 2026-12-15T13:58:59Z | 2026-12-15T13:59:52Z | 0 | ABSENT |
| total | 2026-12-15T13:52:10Z | 2026-12-15T13:59:52Z | 7 | ABSENT |
