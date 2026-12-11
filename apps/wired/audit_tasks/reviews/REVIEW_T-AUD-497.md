# REVIEW T-AUD-497 (Si-poisoning direction: dependants survey and research prompt; Cowork inline 2026-12-11)

**Verdict: done (re-scoped), score 1, t=1/1.** No implementer. The registered fix was not made: the survey shows
the repo split in two, so the direction goes to a primary source first.

## Survey (Cowork grep, `silicon|silicone` over labs/ and apps/)
- Biased low / false lean -> ECU enriches -> runs rich: `labs/gaslab/wiki/05_fault_atlas_part_a.md:107`,
  `04_inter_gas_grammar_validity_gates.md:171`, `07_catalyst_postcat_logic.md:134` (ROUTES_TO
  FAULT_O2_SENSOR_BIASED_LOW), `labs/dtclab/wiki/09_gas_reverse_lookup.md:112`,
  `labs/comlab/registry/graph/v2_docs/ingest_ready/case_library/ecu_fault.md:150`, and code
  `labs/comlab/comlab/schemas/vocabulary.py:267` (`O2_SENSOR_BIASED_LOW  # ... silicone poisoning`).
- Pinned high / false rich -> ECU leans -> runs lean: `labs/obdlab/research/AUDIT_ANSWERS_OBDLab.md:53`,
  `research/chunks/o2-logic/03_failure-modes-taxonomy.md:24`, `research/chunks/fuel-trim/07_...:23`, the obdlab
  graph; and local literature L0133 (tier C), on which T-AUD-463 ruled W0476/W0479 CONTRADICTED.
- Lost: rewriting gaslab line 107 to the L0133 direction now (one tier-C trade line against five labs and a code
  enum; a wrong fix would spread).

## Deliverable
- `external_research/RESEARCH_T-AUD-497_20261211.md` + `.map.csv` (Q01: direction, voltage, resulting lambda/CO).
- Fix row T-AUD-503 registered: rule the answer, then align every dependant above to it.
