# T-AUD-506 plan correction 1 (Windows Cowork, 2026-12-11)

**Plan review verdict: PROCEED with corrections C1-C5.** The corrections are written into the task file, on its `Plan:`
line.

Second model: Codex gpt-6.2-sol medium.
- Embedded prompt: `C:/4DApp/recheck/codex/T-AUD-506_plan_prompt.md`.
- Out: `C:/4DApp/recheck/codex/T-AUD-506_plan_review.md`.
- Verdict: PROCEED AFTER CORRECTIONS.

- Option (a) is approved: `rule_engine._matching_fault_candidates` skips a fault with `requires_dtc: true`.
  - Facts: gaslab has no DTC input (`grep -rn requires_dtc labs/gaslab/gaslab` finds only the ontology). The fixture
    already calls the fault "unreachable in v1".
  - Rejected: option (b), the `egr_equipped` gate. It would keep the low-CO catch-all on every EGR car.
- Each Codex finding was re-derived:
  - The `find_overlaps` import (C1).
  - The v7 report covers cases moved by changed competitors (C3).
  - A field-level check of the W1671 edit (C4).
  - The R6 stop also covers the gaslab-code dry run (C5).
- Rejected: narrowing the validator exemption to the name EGR_DILUTION_MISFIRE. C2 keeps the field key, as the engine
  uses.
