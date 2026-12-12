# T-AUD-590 — authoring sidecar (Windows Cowork, 2026-12-12)

Input: the T-AUD-590 survey (`C:/4DApp/recheck/T-AUD-590/survey.md`), after the T-AUD-591/592 data rows, and the
measured variants A, B, AB and AB2 in the same folder. Tier 3 (guard logic): Opus 5.5 medium headless; Plan NONE (two
one-value edits, measured); Codex reviews the result.

### Verified context ###
1. At BASE b8de2944: P0 once (integration_shim.py:1111, `_strict_support`); the VL-001 `rule_id` is at
   vacuum_leak.json:6, and its first chemistry row is LEAN_MIXTURE DEFINITIVE.
2. CSV-121 and CSV-122 resolve FLAT_CAMSHAFT (NOx 55-60 is above the NORMAL_OPERATION box's 50). `_strict_support`
   applies only on NORMAL_OPERATION, so EL-001, LC-001 and MF-002 fire on one SUGGESTIVE row (longft1 >= 10). EXT-233
   (NORMAL_OPERATION) resolves VL-001, which has two SUGGESTIVE rows, at its 0.85 ceiling over CF-002 (ceiling 0.8).
3. Runs: base `20261212_121931` (yardstick AUD592). A alone (variantA.py): CSV-121/122 -> VL-001,
   EXP-N025 family PASS -> FAIL (60 / 88). B alone: EXT-233 PASS (58 / 87). AB2 (`20261212_122306`) and the real patch
   (`20261212_122413`): the six P2 lines, 57 / 85, no diff between them.
4. Probe (`probe.py`) at BASE and with the patch: the P3 values.
5. Patch applied (then reverted): comlab 1 failed (`test_vl001_lean_mixture_definitive`, which pins DEFINITIVE: R4)
   and 1078 passed; wired 212 passed; CLAIMS OK x4 and OK facts without a resync.

### Rulings and the tradeoff that lost ###
- R1: FLAT_CAMSHAFT gets the healthy-gas support rule. Lost: widen the NORMAL_OPERATION NOx edge to about 60. That
  needs a domain source (T-AUD-358 set 50), and other clean-gas rows would still resolve FLAT_CAMSHAFT.
- R2: GATING in the rule JSON, as T-COMA-28 did for LC-002. Lost: a VL-001 branch in `_score_rule`, which gives the same
  corpus result but adds code for one rule ID. Lost too: raise CF-002's ceiling, a registry-wide confidence change
  with no source.
- EXP-N025 loses a coincidental family pass (CF-001 on CO2 13.5 alone, for a GPF clog). Accepted: the pass measured
  nothing. The GPF producer gap (P2452) stays recorded.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | patch applied: 1 failed (the R4 pin), 1078 passed |
| step 2 | SIMULATED | patch applied: `212 passed` |
| step 3 | SIMULATED | patch run `20261212_122413`: counts block |
| step 4 | SIMULATED | AB2 vs base: the six P2 lines, `compared 314` |
| step 5 | SIMULATED | patch applied: four `CLAIMS OK` |
| step 6 | SIMULATED | patch applied: `OK facts` |
| step 7 | DEFERRED | nothing for this row's files |

### Exclusivity ###
Edits `integration_shim.py`, `vacuum_leak.json` and two tests. Not parallel with T-AUD-577 or T-AUD-593 (shim rows),
nor with a FACTS.csv row.

### Progress hook ###
T-AUD-590: strict support on FLAT_CAMSHAFT + VL-001 LEAN_MIXTURE GATING; CSV-121, CSV-122, EXT-233 FAIL->PASS expected.

### Cold read ###
skipped, plan-gated: no trigger fired at first dispatch.

### Correction history ###
(none)
