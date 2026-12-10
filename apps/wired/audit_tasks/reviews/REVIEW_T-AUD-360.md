# REVIEW T-AUD-360 (lean vs exhaust_leak survey, read-only; Cowork 2026-12-10)

**Verdict: ACCEPT, score 2, t=1/1.** Opus 5.5 medium headless. Survey `surveys/T-AUD-360_lean_vs_exhaust.md` (Q1-Q4),
committed by Cowork. Read-only row: no second review.

## Facts and rulings
- The engine (not the router) picks EL-001 on CASE-012/036/EXT-205: LC-002's GATING `LEAN_MIXTURE` fails because the
  probe shows `obs chem=TIMING_RETARDED` (survey :44, :74); EL-001 0.951 beats LC-001 0.95 on base_weight (0.851 vs
  0.85). The router's LEAN_HISTORY discriminator lifts LC-001 to 1.0 as a sibling only (`_reported_fault_score`).
- The ghost-DTC case CSV-068 also reads `chem=TIMING_RETARDED` (survey :175) on healthy gas: the GASLab state is the
  root cause. Registered T-AUD-367 (survey of the classifier path, then a fix row).
- EL-001 listing P0171/P0174 is domain-correct (a pre-O2 exhaust leak reads falsely lean); no change.
- CSV-068/YAML-CSV68: NF-002 is the honest verdict; their LC-002 oracle contradicts their own conclusion. Registered
  T-AUD-368 (oracle fix, tier 1).
- CK0544 (NF-002 co `≤ 0.1` vs W0185 `0.1 – 0.3`): MISMATCH stays; the code holds the band's lower edge, not the band.
