# REVIEW T-AUD-367 (GASLab TIMING_RETARDED survey, read-only; Cowork 2026-12-10)

**Verdict: ACCEPT, score 2, t=1/1.** Opus 5.5 medium headless. Survey `surveys/T-AUD-367_gaslab_timing_retarded.md`
(Q1-Q4), committed by Cowork. Read-only row: no second review.

## Facts and rulings
- Q2: NORMAL_OPERATION (`gas_lab_ontology.yaml:93-102`) rejects healthy idle gas on CO min 0.1 and λ 0.995-1.005
  (bound matching uses Brettschneider λ_chem, 1.015-1.022 for these cases); step 5 (`rule_engine.py:478`) then picks the
  narrowest box, TIMING_RETARDED (deciding edge NOx max 50).
- Q3: 65 of 314 cases carry TIMING_RETARDED; none expects ignition_fault.
- Rulings: CO min -> 0.0 (operator ruling on NF-001: a lower CO is never a fault) and λ -> 0.97-1.03 (S009:232): row
  T-AUD-369, rehearsed (fault_family 96 -> 94). The step-5 fallback invents a fault state for unclassifiable gas:
  against rule 8, row T-AUD-370 (tier 3, plan). NOx edges: T-AUD-358.
