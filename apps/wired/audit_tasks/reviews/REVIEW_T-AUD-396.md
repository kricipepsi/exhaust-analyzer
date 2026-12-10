# Review T-AUD-396 (Opus 5.5 medium headless, tier 2, read-only survey) — ACCEPT 2026-12-10, score 2, t=1/1

## Facts
- Survey `surveys/T-AUD-396_ext216_sensor_override.md`: four headings Q1-Q4; every answer with path:line or probe output
  (probes in `C:/4DApp/recheck/T-AUD-396/`); P1 re-matched on run 20261210_140905. `git status`: only the created files
  plus the soft hand-back record (B32, upheld: author anchor).
- Re-derived by the reviewer: `perception_contradiction.py:186-191` returns `bias_verdict=None, guard_suppressed=True`
  and keeps `lambda_perception_delta`; the shim's `perception` source (`integration_shim.py:438`) reads the field with
  no guard check; 21 rule rows read `lambda_perception_delta` (sensor_fault.json, ecu_fault.json).

## Findings and rulings
1. **Guard leak (confirmed, code).** A suppressed perception comparison still feeds `lambda_perception_delta` to the
   rules; SF-002 fires on it alone (0.85 + 0.10 = 0.95) in 6 of its 12 corpus verdicts (guard True). Ruling: the
   shim's perception source returns None for every perception field when `guard_suppressed` is True (the guard's own
   comment: "route the chemistry fault family instead of fabricating an O2 bias verdict"). Row T-AUD-397, tier 2.
2. **Winner not re-chosen after the router's routing-tag lift (confirmed, design).** RM-006 0.9 -> 1.0 after the shim
   fixed SF-002; only the margin abstain sees the new order (`fault_atlas_router.py:449-463`). Row T-AUD-398, tier 3
   (survey first: the lift's place in ranking is a design choice; delta-v2 re-render is off).
3. **SF-002 description contradicts its chemistry row (confirmed, text).** "gas analyser confirms stoichiometric
   chemistry" vs the rich `O2_SENSOR_BIASED_LOW` box (λ 0.5-1.0) and wiki 05_fault_atlas_part_a.md:105-106. Row
   T-AUD-399, tier 1. SF-002's `perception_flag` is read nowhere (schema only): noted in T-AUD-399's scope as a
   question for T-AUD-398's survey, not fixed here.
4. **EXT-216 oracle (Cowork DISPUTE 2026-12-10).** Label `no_fault` vs confirmed P0172 + MIL, closed loop, LTFT -25 %,
   gas λ 0.82. Ruling deferred to T-AUD-400 after T-AUD-397/398 land, so the case keeps exercising both paths.
