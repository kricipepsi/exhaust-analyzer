# T-AUD-66 — authoring sidecar (Windows Cowork, 2026-12-06)

Input: fix plan `codeaudit/FIX_PLAN_MISMATCH.md` G3 (sourcing row, all three pairs sourced; T-AUD-67 is the fix row). Tier 2: no survey, `Plan: NONE`. Built from the T-AUD-64 file (same sheet, checker, verdicts).

### Verified context ###
1. Pairs from `mismatch_triage.csv`: P048 wiki CO 0.1-0.3 % vs NF-002 <= 0.05 %; P062/P063 wiki NOx < 100 ppm vs NF-002 /
   NF-001 <= 50 ppm. All TYPICAL_RANGE: sourced. Triage side WIKI.
2. Sources (Cowork, firecrawl, `recheck/.firecrawl/aud66`): q1 (quiz sites, a scribd guide, Facebook), q2 (Dipetane NCT,
   motoringchronicle MOT, Reddit, Facebook, StackExchange), q3 (ADEQ study guide PDF, mbs.id.au, quiz sites). Grep finds
   legal limits only ("CO up to 0.3% at idle", "0.2% or less ... at fast idle"); no healthy-idle NOx figure from a source.
   UNSOURCED is an expected outcome for P062/P063.

### Rulings and the tradeoff that lost ###
- **Cowork fetches, the implementer reads** (as T-AUD-60). Lost: the implementer searching on its own.
- **R4: a pass limit is an upper bound, not a healthy reading.** Lost: reading the MOT 0.3 % as "normal" (it would
  move the no-fault gate to the legal ceiling).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | the checker is unchanged since T-AUD-60's smoke test |
| step 2 | RAN | `0` on the spec commit |

### Exclusivity ###
No other implementer runs.

### Progress hook ###
T-AUD-66: G3 no-fault gates (idle CO, NOx), sourced from fetched pages.

### Cold read ###
cold read 2026-12-06: skipped, plan-gated (tier 2, new spec, no contradiction grep hit).

### Correction history ###
(none)
