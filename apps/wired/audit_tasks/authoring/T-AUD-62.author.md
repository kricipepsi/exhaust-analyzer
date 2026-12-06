# T-AUD-62 — authoring sidecar (Windows Cowork, 2026-12-06)

Input: fix plan `codeaudit/FIX_PLAN_MISMATCH.md` G1b (sourcing row for P018 P019; T-AUD-63 is the fix row and starts
with the P020 ruling). Tier 2: no survey, `Plan: NONE`. Built from the T-AUD-60 file (same sheet, checker, verdicts).

### Verified context ###
1. Pairs read from `mismatch_triage.csv`: P018 wiki 2-5 Hz (MPI) vs code 1-2 Hz (warm idle, `repo/labs/comlab/comlab/config/kg/sensor_fault.json:16`);
   P019 wiki 2-5 Hz vs code > 0.5 Hz (warm idle, `repo/labs/comlab/comlab/config/global_fault_registry.json:2877`); P020 wiki < 0.5 vs code < 0.25 Hz
   (a trip threshold: ruled, not sourced, per the 2026-12-06 classification in the fix plan).
2. Sources fetched by Cowork with firecrawl into `recheck/.firecrawl/aud62`: `q1.json` (Facebook x2, YouTube x2,
   gomog AutoTap O2 PDF), `q2.json` (Pico AGT-022, mechanicrank, scribd, armansedghi, smog-tech-training). Grep of the
   files finds rates: AutoTap "once per second at 2500 rpm" (feedback carb), "2 to 3 times per second" (TBI), "5 to 7
   times per second at 2500 rpm" (MPI); Pico "around 1 cycle per second"; smog-tech "between one every two seconds to
   five per second depending on the type of fuel delivery system". None names warm idle: R4 makes the condition explicit.

### Rulings and the tradeoff that lost ###
- **Cowork fetches, the implementer reads** (as T-AUD-60). Lost: the implementer searching on its own.
- **R4 condition rule:** a 2500 rpm rate does not decide a warm-idle value. Lost: treating any rate as the healthy
  band (would mark the code wrong on a condition the code does not use).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | the checker is unchanged since T-AUD-60's smoke test (pass, quote mismatch, missing pair) |
| step 2 | RAN | `0` on the spec commit |

### Exclusivity ###
No other implementer runs.

### Progress hook ###
T-AUD-62: G1b narrowband O2 switching frequency, sourced from fetched pages.

### Cold read ###
cold read 2026-12-06: skipped, plan-gated (tier 2, new spec, no contradiction grep hit).

### Correction history ###
(none)
