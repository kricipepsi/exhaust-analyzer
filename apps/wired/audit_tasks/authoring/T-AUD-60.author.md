# T-AUD-60 — authoring sidecar (Windows Cowork, 2026-12-06)

Input: fix plan `codeaudit/FIX_PLAN_MISMATCH.md` G1a (sourcing row; T-AUD-61 is the fix row). Tier 2: no survey,
`Plan: NONE`.

### Verified context ###
1. Pairs P015 P016 P017 P021 P022 P106 read from `mismatch_triage.csv` (wiki > 0.85 / < 0.4 / > 0.6 / 0.51-0.59 V
   against code > 0.7 / > 0.80 / >= 0.8 / <= 0.35 / >= 0.55 / 0.50 V).
2. Sources fetched by Cowork with firecrawl (key stays in Cowork's session; credits 554 before): `q1.json` (DENSO
   troubleshooting, autotechnician.co.uk, Fluke, forum/video/social), `q2.json` (aa1car, Fluke, autotechnician, HP
   Tuners forum). A third search (NTK) returned nothing.
3. `sourcing_check.py` (Cowork, this commit): a test sheet with the DENSO quote passes; the same quote with one word
   changed gives `ERROR quote not found`; a missing pair and an UNSOURCED row with no note give ERRORs.

### Rulings and the tradeoff that lost ###
- **Cowork fetches, the implementer reads.** The firecrawl key never leaves Cowork's session and the lane needs no
  web access. Lost: the implementer searching on its own (wider reach; the key would enter its log).
- **Verdict vocabulary CODE/WIKI/BOTH/NONE/UNSOURCED**: the fix row needs the side, and an unknown stays its own
  state (rule 8). Lost: a free-text conclusion.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | checker smoke test above (pass, quote mismatch, missing pair) |
| step 2 | RAN | `0` on the spec commit |

### Exclusivity ###
No other implementer runs.

### Progress hook ###
T-AUD-60: G1a narrowband O2 thresholds, sourced from fetched pages.

### Cold read ###
cold read 2026-12-06: skipped, plan-gated (tier 2, new spec, no contradiction grep hit).

### Correction history ###
(none)
