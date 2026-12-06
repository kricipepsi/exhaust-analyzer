# T-AUD-82 — authoring sidecar (Windows Cowork, 2026-12-06)

Input: fix plan `codeaudit/FIX_PLAN_MISMATCH.md` G7 (sourcing row for P037 P038 P044, all TYPICAL_RANGE; T-AUD-83 is
the fix row). Tier 2: no survey, `Plan: NONE`. Built from the T-AUD-68 file (same sheet, checker, verdicts).

### Verified context ###
1. Pairs from `mismatch_triage.csv`: P037 worn engine wiki 35 kPa vs ERR-MW-005 gate `map_kpa < 30`; P038 wrong valve
   timing wiki 45 kPa vs ERR-CT-001 gate `map_kpa < 30`; P044 curb idle wiki ≈ 30-40 kPa vs ERR-SF-004 text 30-50 kPa.
2. Sources (Cowork, firecrawl 2026-12-06, `recheck/.firecrawl/aud82/`): q1 (vacuum gauge chart search: Honda B18
   workshop manual "Low and steady ... late Ignition or valve timing, or loss of compression"; a forum attachment
   "Steady 8 to 14 inches | Incorrect valve timing, vacuum leaks and/or low compression"); q2 (aa1car vacleak,
   OnAllCylinders "A steady low reading between eight and 14 inches of mercury is usually indicative of incorrect
   valve timing", MOTOR magazine, a forum, YouTube). Earlier fetched aa1car text: "Normal vacuum at idle for most
   engines should be 18 to 22 inches Hg" (grep of `recheck/.firecrawl`).

### Rulings and the tradeoff that lost ###
- **Cowork fetches, the implementer reads** (as T-AUD-60/68). Lost: the implementer searching on its own.
- **R4 sea-level conversion** (101.3 kPa, 3.386 kPa/inHg). Lost: leaving units mixed (the verdict needs kPa).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | the checker is unchanged since T-AUD-60's smoke test (pass, quote mismatch, missing pair) |
| step 2 | RAN | `0` on the spec commit |

### Exclusivity ###
No other implementer runs.

### Progress hook ###
T-AUD-82: G7 idle MAP (healthy, worn, valve timing), sourced from fetched pages.

### Cold read ###
cold read 2026-12-06: skipped, plan-gated (tier 2, new spec, no contradiction grep hit).

### Correction history ###
(none)
