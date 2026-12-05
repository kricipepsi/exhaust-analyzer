# T-AUD-53 — authoring sidecar (Windows Cowork, 2026-12-05)

Input: ledger row T-AUD-53 (operator 2026-12-05: triage the code ↔ wiki MISMATCH rows first, then fix by impact).
Tier 3 (domain judgment, new criteria): Opus 5.5 medium, `Plan: NONE` (docs row, no code change), second-model
review on the result.

### Verified context ###
1. **Survey (Cowork, inline).** The MISMATCH rows: `crosscheck_comlab.csv` 142, `crosscheck_dtclab.csv` 3. Grouped
   by (wiki_claim, wiki_value, code_value, unit): 105 pairs over 76 wiki claims, 145 code locations; every wiki
   claim id resolves in the seven registers (0 missing). Sorted by lab, wiki_claim, code_value and numbered P001-P105
   into `codeaudit/triage_input.csv` (commit `f5cd21b`).
2. **Split.** P001-P052 = 35 claims, 77 locations (this row); P053-P105 = 41 claims, 68 locations, including the 3
   DTCLab pairs (T-AUD-54). The boundary falls between W0215 and W0347, so no claim spans both rows.
3. **wiki_class of all 105:** 70 DIAGNOSTIC_THRESHOLD, 28 TYPICAL_RANGE, 4 INTERNAL_PARAMETER, 3 PHYSICAL_CONSTANT.
   Wiki sources: 31 `05_fault_atlas_part_a.md`, 26 `OBDLab_KG_Wiki.md`, 10 `06a`, 9 `03_five_gases_reference.md`.
4. **Checker** `codeaudit/triage_check.py` (Cowork, `f5cd21b`, ruff clean). It checks the header, the pair range and
   order, the input fields byte for byte, the class, fix_side per class, the non-empty fields, and reading_source ids
   against the registers.

### Rulings and the tradeoff that lost ###
- **Triage per distinct pair, not per sheet row** (handoff 2255). Lost: 145 rows, of which 40 are copies.
- **Split into two rows of about 52 pairs** (Cowork; tier-3 reading of code and wiki per pair, estimate 40 min per
  half). Lost: one 80-min row past the 60-min cap.
- **A fourth class, NOT_SAME** (Cowork): the three earlier reviews (T-AUD-30, 47, 33) each found a crosscheck verdict
  on the wrong quantity, so the input can hold false MISMATCHes. Lost: forcing those into TIER, which would hide a
  sheet error.
- **IMPACT wins ties** (R3): a missed IMPACT is a wrong diagnosis; an extra one costs one fix row.
- **No web in the triage:** fix_side is a judgment; the fix row checks it at a primary source by firecrawl. Lost:
  sourcing 52 values now, before the triage shows which ones matter.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | scratch sheet of the 52 input rows + TIER/NONE fields → `TRIAGE OK … rows 52`, exit 0; a sheet with 5 injected defects (51 rows, IMPACT+NONE, bad id, changed input field, empty rationale) → 5 ERROR lines, `TRIAGE FAIL … errors 5`, exit 1 |
| step 2 | DEFERRED | prints nothing when only the sheet, note and RESULT differ from `f5cd21b` |

### Exclusivity ###
No other implementer runs.

### Progress hook ###
T-AUD-53: triage 52 mismatch pairs (IMPACT/ROUND/TIER/NOT_SAME); review the IMPACT list.

### Cold read ###
cold read 2026-12-05: skipped, plan-gated (Plan: NONE row, no contradiction grep hit, not a patched task).

### Correction history ###
(none)
