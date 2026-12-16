I re-ran the plan's checks myself and it holds up. Nothing I tested crashes, gives a wrong value or loses data.

**What I re-ran** (in memory against BASE `eb812fd5`, with R1 and the plan's helper applied around `apply_differentiators`; no file written):
- **Case (a)**, o2 0.9: λ 1.0274, so it sits in the closed-loop band. GDI gives `GDI_INTAKE_VALVE_CARBON`; PORT_INJECTION gives UNCLASSIFIED.
- **Case (b)**, hc 310 with the clearing high-idle reading: idle λ 1.1337, high-idle λ 1.0071, which is inside 0.97–1.03. GDI gives `GDI_INTAKE_VALVE_CARBON`; PORT_INJECTION gives UNCLASSIFIED.
- **Cases (c) and (d)** on GDI give UNCLASSIFIED.
- **`rank_candidates` agrees with `classify`** in all 8 GDI/PORT cases.
- **Red on BASE:** (a) and (b) both give UNCLASSIFIED today.
- **Mutants:** with R1 only and no gate, (c) and (d) both give `GDI_INTAKE_VALVE_CARBON`, so the "drop the gate" and "drop the clearing test" mutants are each caught. Reverting R1 puts λ 1.027 and 1.134 above the old λ max of 1.0, so (a) and (b) fail.

**Where the gate goes (R3):** `classify()` (`rule_engine.py:638`) and `ranking.rank_candidates()` (`ranking.py:264-265`) both go through `_resolve_candidates` and then `apply_differentiators` (`rule_engine.py:341`). They cannot disagree.

**Crash surface:** the gate uses the same `lambda_chem` the box match uses (`_signature_values`, `rule_engine.py:178`), so the band split and the box can't disagree. `lambda_chem` returns `inf` or the 1.0 sentinel when the carbon sum is 0 rather than raising (`brettschneider.py:45-50`). The existing §8.9 and cam-timing code already calls `lambda_chem(reading_high)` on the same inputs, so the gate adds no new way to crash.

**Ruling on the soft UNSATISFIABLE finding:** I accept hc 300 → 310 for (b). Stopping and recording it was the right call: the R5 licence doesn't cover a reading that is valid and in band but loses on rank. Changing `_candidate_rank` belongs to T-AUD-987, and R2 only rules a drop. At hc 310 the reading is just above the LEAN_MIXTURE hc max of 300, so the case still tests the R2 gate itself and not the rank. The rest of the record checks out: the (a) replacement is within the licence, and none of the R4 pairs exceeds the 0.95 threshold.

**[NOTE] An all-zero high-idle reading counts as "clearing".** `G(0,0,0,0,0)` gets λ 1.0 from the sentinel, and its HC and O2 are below the idle values, so the gate keeps `GDI_INTAKE_VALVE_CARBON` (simulated: GDI gives `GDI_INTAKE_VALVE_CARBON`). In production this can't happen: `process.py:44-51` drops any high-idle reading that is INVALID before `classify`. The existing §8.9 LEAN_MIXTURE check has the same exposure. Direct callers of `classify` and `rank_candidates` are not guarded. The optional fix is to also require `sample_validity(reading_high) != INVALID` in the helper; it doesn't block the plan.

I did not run the cross-model second review through the agy lane that the plan-review skill requires, and I wrote no correction file, because this review was read-only. Both are still owed before `Plan: APPROVED.` is set.

VERDICT: PROCEED

## Cowork ruling (2026-12-16)

PROCEED accepted. The NOTE (invalid reading_high counts as clearing) is folded into `corrections/T-AUD-988_plan_correction_1.md` as N1. Plan approved.

PROCEED
