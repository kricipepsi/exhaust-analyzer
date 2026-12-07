# T-AUD-83 — authoring sidecar (Windows Cowork, 2026-12-06)

Input: fix plan G7 after sourcing T-AUD-82 (`codeaudit/sourcing/G7.csv`: P037 CODE, P038 BOTH 54-74 kPa, P044 CODE).
Code gates here; the text side (ERR-SF-004 MAP text, OBDLab wiki valve-timing MAP) split to T-AUD-122. Tier 3
(guard logic: verdict prune gates). Survey and rehearsal by Cowork; `Plan: NONE`. Second-model review after the build.

### Verified context ###
1. Gate rows on `fix/T-AUD-82`: ERR-MW-005 and ERR-CT-001 `map_kpa LESS_THAN 30.0`. ERR-MW-005's own
   `ui_diagnostic_string` says "Vacuum gauge steady but abnormally low at 10-15 inHg" (50-67 kPa): the gate contradicts
   its own text.
2. `test_e2e_cam_timing_chain_stretch` routes `mock_dtc_lab.p0016_cam_timing_retard` (`_ff(map_kpa=25.0)`) to
   ERR-CT-001 on the v1 path; with the gate flipped it fails until the fixture reads 60 kPa. `p0016_cam_timing_retard`
   is also used by `tests/fixtures/comlab_cases.csv` COM-011 / COM-022 and `descriptor.py`; the suite passes with 60.
3. Rehearsal (`recheck/T-AUD-83/`): corpus 0 of 314 changed (223 equal); registry 557/5, comlab 629 → 633, wired 193;
   new test 3 failed 1 passed on the base, 4 passed after; ruff check and format clean.

### Rulings and the tradeoff that lost ###
- **R1** `> 40` for both gates (leaving the normal range). Lost: `> 54` for CT-001; the code `< 30`.
- **Split:** texts to T-AUD-122 (inline tier 1). Lost: one row with two pass lines.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | registry 557 passed 5 skipped; comlab 633 passed |
| step 2 | RAN | wired 193 passed; new test 4 passed (3 failed, 1 passed on the base) |
| step 3 | RAN | changed 0 of 314; accuracy 223 (before 223); gained 0 lost 0 |
| step 4 | RAN | patch saved from the rehearsal diff |

### Exclusivity ###
No other implementer runs.

### Progress hook ###
T-AUD-83: G7 MAP gates MW-005/CT-001 < 30 -> > 40 kPa (low vacuum), fixture 60 kPa.

### Cold read ###
cold read 2026-12-06: skipped, plan-gated (Plan: NONE; rehearsed patch; no contradiction grep hit).

### Correction history ###
(none)
