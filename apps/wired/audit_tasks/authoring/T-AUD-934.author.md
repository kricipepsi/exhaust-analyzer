# T-AUD-934 — authoring sidecar (Windows Cowork, 2026-12-19, pre-authored for the overnight run)

Input: ledger row T-AUD-934 (residual of 835, 673 D15), split strictly by pair group: T-AUD-934 the four
EGR_STUCK_OPEN pairs, T-AUD-1029 the two TIMING_OVER_ADVANCED pairs, T-AUD-1030 CATALYST_OVERWHELMED /
GDI_INTAKE_VALVE_CARBON. Tier 2, lane gemini-4-neon-medium. Survey: `recheck/scratch/preauth_20261219/survey_gaslab.md`
§3 (HEAD 841ee862).

### Verified context ###
1. `gate_exposed_t_aud_934` (test_validators.py:205-216) on HEAD holds 7 pairs; CATALYST_NOT_LIGHTING_OFF /
   TIMING_RETARDED left it (T-AUD-972) and EGR_STUCK_OPEN / RICH_MISFIRE joined it (T-AUD-974, 982). The ledger list
   is stale on those two.
2. This slice: COOLANT_LEAK_INTERNAL/EGR_STUCK_OPEN, EGR_STUCK_OPEN/IGNITION_MISFIRE, EGR_STUCK_OPEN/INCOMPLETE_COMBUSTION, EGR_STUCK_OPEN/RICH_MISFIRE. Ratios by `_specificity`: 0.989, 0.952, 0.995, 0.99.
3. `REASONING_RESOLVED` lives only in test_validators.py (:156); `differentiator_edges` per state in the ontology
   yaml (dna, rpm_differential, physical_check examples at :200-203, :346-348, :282-286); consumer
   `resolution.apply_differentiators` (resolution.py:328).
4. `pytest tests/unit/test_validators.py -k collision_audit` -> `1 passed, 7 deselected`; gaslab suite
   `601 passed, 1 skipped, 4 deselected`; v7 `122/274`.

### Rulings and the tradeoff that lost ###
- Edge (A) before reasoning entry (B) before research (C). Lost: widen or narrow boxes to break ties (box values are
  domain numbers; rows T-AUD-994..997 rule those by evidence).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | `1 passed, 7 deselected` (fact 4) |
| step 2 | RAN | `601 passed, 1 skipped, 4 deselected` |
| step 3 | RAN | `122/274` |
| step 4 | DEFERRED | empty after the commits |

### Exclusivity ###
gas_lab_ontology.yaml and test_validators.py: the three slices run one after another (934, 1029, 1030), never in
parallel, and not beside T-AUD-1021 if its plan touches the ontology.

### Progress hook ###
T-AUD-934: 934 pair slice resolved by edge, reasoning entry, or named for research.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
