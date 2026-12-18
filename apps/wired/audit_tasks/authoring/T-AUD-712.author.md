# T-AUD-712 — authoring sidecar (Windows Cowork, 2026-12-19, pre-authored for the overnight run)

Input: ledger row T-AUD-712 (F-D2-4). Tier 3, Plan REQUIRED, lane gemini-4-neon-high. Survey:
`recheck/scratch/preauth_20261219/survey_comlab.md` §3 (HEAD 841ee862).

### Verified context ###
1. Probe F-D2-4 on HEAD: `enrichment: engine [] ['See diagnostic verdict for next steps.']`, `power_loss: 1.8
   catalyst_idx: None`, `RESULT: defect reproduces (engine / [] / placeholder step / 0.0 power loss)`.
2. integration_shim.py:1575-1576 placeholder step; :1588-1600 `performance_analytics` and `fault_enrichment` literals.
3. fault_atlas_router.py:529-558 replaces only `kinetic_power_loss_pct` from `PowerLossAnalytics.compute`.
4. response.py:110-120 `FaultEnrichment`: component_group str, ui_remediation_steps min 1, max 8.
5. UI readers: apps/ui/app.py:969, 1092-1098 (component group, subsystems, failure mode, steps), 1102-1103.
6. Suites at 841ee862: comlab `1332 passed, 5 skipped`; wired `327 passed`; ui `171 passed`.

### Rulings and the tradeoff that lost ###
- Plan chooses A (wire from an existing source) only with full family coverage, else B (stop emitting). Lost: author
  new remediation text in this row (domain content with no source).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | NEW; not the placeholder triple |
| step 2 | RAN | `defect reproduces` on HEAD (fact 1) |
| step 3 | RAN | `1332 passed, 5 skipped` |
| step 4 | RAN | `327 passed` |
| step 5 | RAN | `171 passed` |
| step 6 | DEFERRED | empty after the commits |

### Exclusivity ###
integration_shim.py `_translate_to_output`, response.py, apps/ui/app.py. Not with T-AUD-1020 (shim), T-AUD-1000
(power loss / router) or T-AUD-986 (app.py).

### Progress hook ###
T-AUD-712: verdict enrichment from a real source or empty; no fixed engine/[]/placeholder.

### Cold read ###
skipped, plan-gated.

### Correction history ###
(none)
