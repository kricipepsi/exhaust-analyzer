# T-AUD-68 — authoring sidecar (Windows Cowork, 2026-12-06)

Input: fix plan `codeaudit/FIX_PLAN_MISMATCH.md` G4a (sourcing row for P045 P046; T-AUD-69 is the fix row and starts
with the P050 / P100 ruling). Tier 2: no survey, `Plan: NONE`. Built from the T-AUD-62 file (same sheet, checker, verdicts).

### Verified context ###
1. Pairs from `mismatch_triage.csv`: P045 wiki HC <= 50 ppm vs code < 100 ppm; P046 vs < 120 ppm (TYPICAL_RANGE,
   sourced). P050 (CO < 0.3 vs < 0.5 %) and P100 (CO < 0.05 vs <= 0.5 %) are DIAGNOSTIC_THRESHOLD: ruled in T-AUD-69.
2. Sources (Cowork, firecrawl, `recheck/.firecrawl/aud68/q2.json`; the first search timed out and wrote nothing):
   aa1car, Walker five-gas chart, Tomorrow's Technician, Smog Tech Institute, Industrial Monitor Direct. Grep finds
   "less than 50 ppm on most late-model engines" and "Values under 100 ppm at steady state are normal for an engine
   with a functioning catalyt[ic]" (a seller's blog).

### Rulings and the tradeoff that lost ###
- **Cowork fetches, the implementer reads** (as T-AUD-60). Lost: the implementer searching on its own.
- **R4: two values, the matching condition decides.** Lost: the higher value by default.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | the checker is unchanged since T-AUD-60's smoke test (pass, quote mismatch, missing pair) |
| step 2 | RAN | `0` on the spec commit |

### Exclusivity ###
No other implementer runs.

### Progress hook ###
T-AUD-68: G4a tailpipe HC with a working catalyst, sourced from fetched pages.

### Cold read ###
cold read 2026-12-06: skipped, plan-gated (tier 2, new spec, no contradiction grep hit).

### Correction history ###
(none)
