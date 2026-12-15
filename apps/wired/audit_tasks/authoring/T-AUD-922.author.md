# T-AUD-922 — authoring sidecar (Windows Cowork, 2026-12-15, day)

Input: ledger row T-AUD-922 (split from T-AUD-824, plan correction 01 C3; T-AUD-671 D11 R2). Tier 2, Opus 5.5 medium headless (operator ruling 2026-12-15: "still no agy - work with opus 5.5 medium"). Plan NONE.

### Verified context ###
1. `response.py:128` `kinetic_power_loss_pct: float`; producers of a fixed 0.0: `integration_shim.py:1593`, `lab_pipeline_aggregator.py:303`; router replaces only when gas present (`fault_atlas_router.py:571`).
2. UI reader `apps/ui/app.py:1083` formats `:.1f`.
3. Rehearsal on worktree `recheck/wt922` at `c55807b5`: comlab 1190p/5s, wired 296, ui 157 after R1-R3; ui fails without R3.

### Rulings and the tradeoff that lost ###
- Shim base value None, router fills on gas present. Lost: a None branch inside the router (two places to keep in step).
- Fatal-abort path also None (no computation ran). Lost: keep 0.0 there (same fabrication).
- compute() on gas None stays T-AUD-865 (strict split; shares response.py, so it runs after this row).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | D11 NOREPRO 19.4 after rehearsal |
| step 2 | RAN | comlab count above |
| step 3 | RAN | wired count above |
| step 4 | RAN | ui count above |
| step 5 | DEFERRED | see Verification |

### Exclusivity ###
response.py, integration_shim.py, lab_pipeline_aggregator.py, apps/ui/app.py.

### Progress hook ###
T-AUD-922: kinetic_power_loss_pct is None when not computed; UI shows N/A.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
