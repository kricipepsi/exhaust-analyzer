# REVIEW T-AUD-394 (LC-003/SF-004 MAF legs on maf_per_litre at warm idle; Cowork 2026-12-10)

**Verdict: ACCEPT, score 3, t=1/1.** Opus 5.5 medium headless. Commits `fc10efa8` (code, rules, tests), `13d7719c`
(register, facts), `e589f6ac` (note, result), all on `audit-T-AUD-394`. Codex second review APPROVE
(`reviews/CODEX_T-AUD-394.md`, 9 cited checks, 0 findings). Codex's first call returned a bare `APPROVE` with no cited
material: void, re-asked once with a demand for cited checks.

## Facts re-derived (Cowork re-ran every step)
- Diff matches R1-R6: `_maf_per_litre(maf, litres, rpm, ect_c)` is None on unknown input, litres <= 0, rpm > 1100 or
  ECT < 70; `_resolve_derived` passes `rpm` and `ect_c`; LC-003 `maf_per_litre lt 0.30`, SF-004 `maf_per_litre gt 3.5`,
  units `g/s per litre`, SF-004 description re-worded; 9 NEW tests; three tests re-keyed.
- Step 1 `1053 passed, 5 skipped` (base 1044 + 9); step 2 `209 passed`; ui `138 passed`.
- Step 3 counts 85/149/7/112/75/5 (P3; fault_family 84 -> 85). Step 4 vs base `20261210_171528`:
  `era2_017 LC-003 -> VL-001`, `changed 82 compared 314` (P2).
- Step 5 four `CLAIMS OK`; step 6 `OK facts`, CONFIRMED 130 -> 132, PARTLY 317 -> 315 (CK0447, CK0646). Tree clean.

## Assumptions the implementer worked past (both accepted)
- era2_017 `obd_engine_rpm` column 2500 vs freeze frame 2800: both > 1100, same outcome.
- BASE = dispatch sha `10919c80` (First action), not the ruling commit.

## Too small for a row
- The shim writes the coolant bound as a literal `70.0`; `_FF_WARM_ECT_C = 70.0` (OBDLab ECT_WARM_THRESHOLD) holds the
  same value. No value differs today.

## Finding outside the row -> T-AUD-410
The dtclab wiki still states "≈ 1 g/s per litre of displacement at curb idle" (`labs/dtclab/wiki/05_fuel_air_metering.md`,
`10_nonstart_diagnostics.md`, and the `Vault/` copies), which the research answer contradicts (MF01/MF02).
