# T-AUD-364 — authoring sidecar (Windows Cowork, 2026-12-10)

Input: ledger ruling T-AUD-364 (post-engine lifts never take a rule above max(its engine score, its ceiling)); survey
`surveys/T-AUD-364_router_ceiling.md` (evidence-verifier, 2026-12-10). Tier 3, Opus 5.5 medium headless, Plan: REQUIRED.

### Verified context ###
1. `integration_shim.py:877` `return min(score_to_boost + 0.10, 1.0)` (L1, no ceiling); ceiling only at :1080-1081.
2. Router L3 (:388-397), L4 (:441-446), L5 (:462-474) never read `confidence_ceiling`; apps/wired runs ctxmod and
   delta_v2 off (composition.py:248, lab_pipeline_aggregator.py:111-114).
3. Step 6 probe on run 20261210_112836 prints `exceed 16` over 84 rules (Cowork re-run, matches the survey Q5).
4. `claims_comlab.csv` holds 62 claims in the shim and router: R5 resync `comlab-code` needed.

### Rulings and the tradeoff that lost ###
- R1 cap = max(pre-lift score, ceiling or 1.0). Lost: cap at the ceiling only (would lower a pre-lift score above
  the ceiling, e.g. a base-weight fallback); remove the lifts (they encode C2-C9 decisive evidence).
- R2 left to the plan: clamp site, tie handling, reported score; each with a measured v7 delta.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | gaslab P4 + NEW |
| step 2 | DEFERRED | comlab P2 + NEW |
| step 3 | DEFERRED | apps/wired P3 |
| step 4 | SIMULATED | L1 score clamp only, restored after: family 98, code 160, state 12, confidence 114 (base 91/156/8/115) |
| step 5 | SIMULATED | 7 moved: PDF-HI-005/010, YAML-PDF_HI_010, case_014 NF-001 -> SF-001; EXP-N002/N004, case_001 EF-001 -> MF-002/MF-001; 2 PASS -> FAIL (run 20261210_125755) |
| step 6 | RAN | base `exceed 16` (run 20261210_112836); SIMULATED L1 clamp `exceed 4` (NS-001/002/004/005) |
| step 7 | DEFERRED | four `CLAIMS OK` |
| step 8 | DEFERRED | empty except parallel ruling-row files |

### Exclusivity ###
Edits comlab shim and router and the comlab code register; the parallel ruling rows touch only local_ruling files.

### Progress hook ###
T-AUD-364: ceiling clamp after every post-engine lift (shim override boost, router prior/discriminator/delta).

### Correction history ###
- 2026-12-10 plan gate: option (b) (rank on the lifted score, report min(score, max(pre_lift, ceiling))); measured
  exceed 16 -> 0, 0 winners moved, confidence 115 -> 111. Codex PROCEED AFTER CORRECTIONS (no-winner guard, abstain
  policy, test strength, register command). Cowork re-derived each; C1-C5 written; C2 keeps the ranking-selected
  runner-up (lost: highest capped score among different-family rules).

### Cold read ###
cold read 2026-12-10: skipped, plan-gated (Plan: REQUIRED).
