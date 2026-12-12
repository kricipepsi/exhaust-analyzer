# T-602 OBDMID evidence (read-only)

Sources searched, in order:
1. `C:/4DApp/library/topics/07_obd_dtc_diagnostics/trade/2008 MY OBD System Operation.md` (EVIDENCE)
2. `C:/4DApp/library/topics/06_air_intake_maf_egr/trade/REVISION DATE NOVEMBER 9, 2015.md` (EVIDENCE)
3. `C:/4DApp/library/topics/06_air_intake_maf_egr/trade/Revision Date October 6, 2014.md` (EVIDENCE)
4. Research answers (ANSWER). The path in the task (`C:/4DApp/library/research/answers/`) does not exist. The files used are `C:/4DApp/external_research/answers/T-AUD-256_20261208.a.md` and `C:/4DApp/external_research/answers/T-AUD-256_20261208.b.csv` (the .b file is a CSV, not .md).

Short names below: F1 = 2008 MY OBD System Operation.md; F2 = REVISION DATE NOVEMBER 9, 2015.md; F3 = Revision Date October 6, 2014.md. All paths are under `C:/4DApp/library/topics/07_obd_dtc_diagnostics/trade/` (F1) or `C:/4DApp/library/topics/06_air_intake_maf_egr/trade/` (F2, F3).

Note on column layout: in the library tables the first column is the Monitor ID and the second is the Test ID. The `$81` and `$82` values appear only in the second column.

## Table

| MID | What the source says it monitors (short) | Verbatim quote | path:line | class | NOT FOUND |
|---|---|---|---|---|---|
| $01 | Front HO2S monitor (table header; $01 is the MID in first column) | `J1979 Front HO2S Mode $06 Data` | F1 `2008 MY OBD System Operation.md:2483` (MID row at :2488) | EVIDENCE | |
| $02 | Rear HO2S functional check (table header; $02 MID at :2690) | `J1979 Rear HO2S Functional Check Mode $06 Data` | F1 `2008 MY OBD System Operation.md:2685` | EVIDENCE | |
| $03 | Rear HO2S functional check table (MID $03 at :2698) | `J1979 Rear HO2S Functional Check Mode $06 Data` | F1 `2008 MY OBD System Operation.md:2685` | EVIDENCE | |
| $05 | Front HO2S table (MID $05 at :2496) | `J1979 Front HO2S Mode $06 Data` | F1 `2008 MY OBD System Operation.md:2483` | EVIDENCE | |
| $06 | Rear HO2S functional check table (MID $06 at :2694) | `J1979 Rear HO2S Functional Check Mode $06 Data` | F1 `2008 MY OBD System Operation.md:2685` | EVIDENCE | |
| $21 | Catalyst monitor Bank 1 index ratio | `Bank 1 index-ratio and max. limit` | F1 `2008 MY OBD System Operation.md:456` (MID $21 at :454) | EVIDENCE | |
| $22 | Catalyst monitor Bank 2 index ratio | `Bank 2 index-ratio and max. limit` | F1 `2008 MY OBD System Operation.md:460` (MID $22 at :458) | EVIDENCE | |
| $31 | EGR: DPFE stuck-open delta pressure (F1). F2 names $31 as a different item (see notes) | `Delta pressure for stuck open test and threshold` | F1 `2008 MY OBD System Operation.md:4055` (MID $31 at :4053) | EVIDENCE | |
| $32 | EGR/DPFE hose check: upstream delta pressure (P1405) | `Delta pressure for upstream hose test and threshold (P1405)` | F3 `Revision Date October 6, 2014.md:6523` (MID $32 at :6521) | EVIDENCE | |
| $35 | VCT: camshaft advanced position error, Bank 1 | `Camshaft Advanced Position Error Bank 1` | F1 `2008 MY OBD System Operation.md:5380` (MID $35 at :5378) | EVIDENCE | |
| $36 | VCT: camshaft advanced position error, Bank 2 | `Camshaft Advanced Position Error Bank 2` | F1 `2008 MY OBD System Operation.md:5388` (MID $36 at :5386) | EVIDENCE | |
| $39 | EVAP monitor range (summary row only; no $39 row in F1/F2/F3, see notes) | `EVAP Monitor ($39-$3C)` | `C:/4DApp/external_research/answers/T-AUD-256_20261208.b.csv:18` (row F017). Source URL in the row: `https://www.obdautodoctor.com/tutorials/obd-mode-06-explained/` | ANSWER | |
| $3A | EVAP Phase 0 initial tank vacuum / pressure limits (P1450) | `Phase 0 Initial tank vacuum and minimum vacuum limit (data for` | F1 `2008 MY OBD System Operation.md:1470` (MID $3A at :1468) | EVIDENCE | |
| $3B | EVAP Phase 2 0.040" cruise leak check (P0442) | `Phase 2 0.040” cruise leak check vacuum bleed-up and` | F1 `2008 MY OBD System Operation.md:1485` (MID $3B at :1483) | EVIDENCE | |
| $3C | EVAP Phase 2 0.020" idle leak check (P0456) | `Phase 2 0.020” idle leak check vacuum bleed-up and maximum` | F1 `2008 MY OBD System Operation.md:1490` (MID $3C at :1488) | EVIDENCE | |
| $3D | EVAP fresh-air / blocked-line flow check (Blocked EVAP fresh air line) | `Blocked EVAP System Fresh Air Line` | F2 `REVISION DATE NOVEMBER 9, 2015.md:1492` (MID $3D at :1490; table header :1485 `J1979 Fresh Air Line Flow Check Mode $06 Data`) | EVIDENCE | |
| $41 | HO2S11 heater current | `HO2S11 Heater Current (P0053)` | F3 `Revision Date October 6, 2014.md:3824` (MID $41 at :3822) | EVIDENCE | |
| $42 | HO2S12 heater current | `HO2S12 Heater Current (P0054)` | F3 `Revision Date October 6, 2014.md:6145` (MID $42 at :6143) | EVIDENCE | |
| $45 | HO2S21 heater current | `HO2S21 Heater Current (P0059)` | F3 `Revision Date October 6, 2014.md:3828` (MID $45 at :3826) | EVIDENCE | |
| $61 | EVAP Phase 0 initial tank vacuum (P1450) | `Phase 0 Initial tank vacuum and minimum vacuum limit (data for` | F1 `2008 MY OBD System Operation.md:1136` (MID $61 at :1134) | EVIDENCE | |
| $71 | Not in any file | none | none | NOT FOUND | NOT FOUND |
| $81 | Not a MID in these files; appears only as second-column Test ID (e.g., under $A1) | `Total engine misfire and emission threshold misfire rate (updated` | F1 `2008 MY OBD System Operation.md:677` (TID $81 at :676 under MID A1 at :675) | NOT FOUND (as MID) | NOT FOUND |
| $82 | Not a MID in these files; appears only as second-column Test ID (e.g., under $A1) | `Highest catalyst-damage misfire and catalyst damage threshold misfire` | F1 `2008 MY OBD System Operation.md:682` (TID $82 at :681 under MID A1 at :680) | NOT FOUND (as MID) | NOT FOUND |
| $A1 | Misfire: total engine misfire rate (MID printed as `A1`, no $ prefix) | `Total engine misfire and catalyst damage misfire rate (updated every` | F1 `2008 MY OBD System Operation.md:672` (MID A1 at :670) | EVIDENCE | |
| $A2 | Misfire cylinder range (range statement only, no row for $A2 in F1/F2/F3) | `Misfire OBDMIDs $A1 (general) and $A2-$AD (cylinder 1-12) exist in the standard table.` | `C:/4DApp/external_research/answers/T-AUD-256_20261208.a.md:43` (row F041). Source URL in the row: `https://artyg.darkintel.org/documents/SAE%20J1979.pdf` (SAE J1979 2006 ballot draft, p.195) | ANSWER | |
| $A3 | Misfire cylinder range (range statement only) | `Misfire OBDMIDs $A1 (general) and $A2-$AD (cylinder 1-12) exist in the standard table.` | `C:/4DApp/external_research/answers/T-AUD-256_20261208.a.md:43` (row F041) | ANSWER | |
| $AD | Misfire cylinder range (range statement only) | `Misfire OBDMIDs $A1 (general) and $A2-$AD (cylinder 1-12) exist in the standard table.` | `C:/4DApp/external_research/answers/T-AUD-256_20261208.a.md:43` (row F041) | ANSWER | |
| $E1 | Not in any file | none | none | NOT FOUND | NOT FOUND |

## Lines in files 1-3 that list the 0.040" or 0.020" EVAP test with a MID

- F1 `2008 MY OBD System Operation.md:1483-1485`: MID `$3B` at :1483, description `Phase 2 0.040” cruise leak check vacuum bleed-up and` at :1485 (second line: `maximum vacuum limit (data for P0442 – 0.040" leak)`, :1486).
- F1 `2008 MY OBD System Operation.md:1488-1491`: MID `$3C` at :1488, description `Phase 2 0.020” idle leak check vacuum bleed-up and maximum` at :1490 (second line :1491: `vacuum limit (data for P0456 – 0.020" leak)`).
- F2 `REVISION DATE NOVEMBER 9, 2015.md:2229`: table header `J1979 EONV 0.020" EVAP monitor Mode $06 Data`, with MID `$3C` at :2234 (`$3C` / `$84`, :2236 `Phase 3 stabilized leak check - Fuel Tank Side.`).
- F3 `Revision Date October 6, 2014.md:1674-1676`: MID `$3B` at :1674, description `Phase 2 0.040” cruise leak check vacuum bleed-up and test limits` at :1676 (second line :1677 `(data for P0442 – 0.040" leak)`).

Not counted above (MID with EONV/0.020 header but no 0.020 text on the line): F1 `2008 MY OBD System Operation.md:1761` (`J1979 EONV EVAP monitor Mode $06 Data`, $3C rows :1766-1775); F3 `Revision Date October 6, 2014.md:2028` (`J1979 EONV EVAP monitor Mode $06 Data`, $3C rows :2033-2043, text `EONV Positive Pressure Test Result and Limits (data for P0456)` at :2035).

## Notes on conflicts and search coverage (no verdicts)

- $31: F1:4055 names it as DPFE EGR stuck-open delta pressure. F2:5094 (`Normalized MAP differential (range 0 – 2)`, table at :5087) and F3:6873 is $33 with `Normalized MAP differential (range 0 – 2) (P0400)` (`$33` at F3:6873-6875). The answer `.a.md:44` names `EGR monitor OBDMID $31 bank 1`.
- $33 (not in the task list) appears in F1:4815 as `EGR Degradation Index` and in F3:6873 as `Normalized MAP differential`.
- $39: F1, F2 and F3 contain no `$39` MID row. The string `39` appears only as numeric lookup data (F1:6099; F3:10311). The `.b.csv:18` row is the only source naming `$39`, and it is a range.
- $A2, $A3, $AD, $E1, $71: searches `\$(A2|A3|AD|E1|71|39|33|41|45|42)` across `C:/4DApp/library/topics` (all .md) and standalone (no $) MID-line patterns in F1, F2, F3 returned no $A2/$A3/$AD/$E1/$71 hits. Only the answer files contain them.
- $81 and $82 appear as MIDs nowhere; they are second-column Test IDs in every table where they occur.
- Searches run: grep of MID patterns and `0.040|0.020|EVAP` in F1, F2, F3; grep of `^\s*\$?MID\s*$` in F1, F2, F3; grep of `mode \$06` (case-insensitive) in F1, F2, F3; grep of answer `.a.md` and `.b.csv` for the MID list.
