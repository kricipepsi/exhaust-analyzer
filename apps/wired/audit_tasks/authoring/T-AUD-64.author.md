# T-AUD-64 — authoring sidecar (Windows Cowork, 2026-12-06)

Input: fix plan `codeaudit/FIX_PLAN_MISMATCH.md` G2 (sourcing row, all five pairs sourced; T-AUD-65 is the fix row). Tier 2: no survey, `Plan: NONE`. Built from the T-AUD-62 file (same sheet, checker, verdicts).

### Verified context ###
1. Pairs from `mismatch_triage.csv`: P026/P027 wiki flat 0.4-0.6 V vs code 0.6-0.7 V (post-repair texts); P034/P035
   wiki dead-cat mirrors 0.1-0.9 V vs code gates 0.4 / 0.5 V; P036 vs code text flat ~0.45 V. All TYPICAL_RANGE: sourced.
2. Sources fetched by Cowork with firecrawl into `recheck/.firecrawl/aud64`: `q1.json` (Facebook, gearmedic, tacomaworld,
   brakeandfrontend, s10forum), `q2.json` (JustAnswer, Facebook, integrityautoinc, diagedge, Reddit). Grep finds q2
   "the downstream sensor should read a fairly steady voltage around 0.6-0.9 V and switch slowly".

### Rulings and the tradeoff that lost ###
- **Cowork fetches, the implementer reads** (as T-AUD-60). Lost: the implementer searching on its own.
- **R4 keeps healthy and dead-catalyst quantities apart.** Lost: one band for both (a healthy quote would decide a
  dead-catalyst gate).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | the checker is unchanged since T-AUD-60's smoke test |
| step 2 | RAN | `0` on the spec commit |

### Exclusivity ###
No other implementer runs.

### Progress hook ###
T-AUD-64: G2 downstream O2 voltage, sourced from fetched pages.

### Cold read ###
cold read 2026-12-06: skipped, plan-gated (tier 2, new spec, no contradiction grep hit).

### Correction history ###
(none)
