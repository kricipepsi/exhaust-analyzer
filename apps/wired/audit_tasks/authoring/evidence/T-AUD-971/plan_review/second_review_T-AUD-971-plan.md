I found one defect, in the R4 guard. The rest of the plan holds up against the repo.

### Finding 1: the R4 guard turns leak readings at the two non-idle engine states into `UNCLASSIFIED`

**Where:** Plan › Approach step 2 (`_is_undiluted_lean_mixture`) and Plan › "The new gate (R4)" › "Runs over".

**Why it happens:**
- The guard decides that a reading is lean exhaust by testing it against the `LEAN_MIXTURE` box alone (`_signature_matches(lean, …)`). It never checks the engine state.
- The collision rule runs in every engine state except CRANKING and COLD_OPEN_LOOP_INVALID, which return earlier in `classify` (`rule_engine.py:562-565`). So when the guard skips the leak arm, the reading goes on to bound matching. At `REGULATORY_HIGH_IDLE` and `STRESS_IDLE`, bound matching then finds nothing.
- Bound matching skips every fault whose `operating_state` differs from the current engine state (`rule_engine.py:270`). All 34 ontology faults are `"STABILIZED_IDLE"` (counted with `grep operating_state: … | uniq -c`).
- With no candidates, `classify` returns `UNCLASSIFIED` (`rule_engine.py` Step 5). `ranking.py:245` calls the same `_definitive_match`, so the ranked list loses the leak in the same way.

**Evidence:** I ran a stdin script in memory, with no file writes. It used R1 applied in memory and the guard's effect (leak arm skipped) on hc 100, co 0.45, co2 13.2, o2 2.9, nox 50 (λ 1.13), with the T-AUD-975 `_dna()`. The guard's three conditions are all true for this reading in every state.

| sensor | engine state | R1 alone | R1 + guard |
|---|---|---|---|
| NARROWBAND, WIDEBAND | STABILIZED_IDLE | EXHAUST_AIR_LEAK | LEAN_MIXTURE (intended) |
| NARROWBAND, WIDEBAND | REGULATORY_HIGH_IDLE | EXHAUST_AIR_LEAK | **UNCLASSIFIED** |
| NARROWBAND, WIDEBAND | STRESS_IDLE | EXHAUST_AIR_LEAK | **UNCLASSIFIED** |

At those two states, bound matching gives `[]`; at STABILIZED_IDLE it gives `['LEAN_MIXTURE', 'EGR_STUCK_OPEN']`.

This is the same failure the plan gives as its reason for rejecting option (iii) ("out of the leak into no box (UNCLASSIFIED), wider than the ruling"; Choices table, R4 row). R4 rules only on idle readings (Goal: "lean idle reading"), so the non-idle readings must keep the leak. Neither the 150,822-reading sweep nor the suite run can show the problem: neither varies the engine state. The planned mutants and the R6(c) cases are all `STABILIZED_IDLE`, so they cannot catch it either.

**Fix for the redispatch:**
- Gate the guard on `engine_state.value == LEAN entry["operating_state"]`, by passing `engine_state` into the helper.
- Add an R6 case: the (c) reading at `REGULATORY_HIGH_IDLE` should stay `EXHAUST_AIR_LEAK`.
- Add a mutant that drops the state check and makes that case fail.

### Checked, no finding
- **R2 (b2) reading:** it lies outside the CAM_TIMING_RETARDED_MAP box (co2 10.0 < 10.5, nox 20 > 10; `gas_lab_ontology.yaml:440-445`). The DNA gate runs in `resolution.py`, after `_matching_fault_candidates`, so the plan's assertion that VRDR and GDI_HPFP are candidates holds on both DNA types.
- **(d) edge + 0.01 on hc:** `GasReading` is a plain dataclass with a range check (`contracts.py:164-170`), so hc 500.01 does not raise.
- **Test count:** m = 4 is correct (`_RICH_CASES` at `test_t_aud_975…:59,64`). n = 25, so the expected suite result is 496 passed.

VERDICT: RETHINK

## Cowork ruling (2026-12-16)

Finding 1 re-derived (rule_engine.py:270; 34/34 faults STABILIZED_IDLE) and confirmed. Fix folded into `corrections/T-AUD-971_plan_correction_1.md`; plan approved with that correction.

PROCEED
