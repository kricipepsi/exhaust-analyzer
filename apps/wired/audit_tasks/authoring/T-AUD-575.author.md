# T-AUD-575 — authoring sidecar (Windows Cowork, 2026-12-12)

Input: the T-AUD-575 ledger row (Codex plan review of T-AUD-555). Tier 3 (guard logic, a design choice between two
approaches): Opus 5.5 medium headless; Plan REQUIRED (the measured variant breaks a pinned lean test); Codex reviews
the plan and the result.

### Verified context ###
1. At BASE 8ca53922+: P0 once in the ontology (line 170), P1 twice in rule_engine.py (lines 65, 90), P4 at
   test_rule_engine.py:976 (`grep -n`).
2. D40 and D60 from the mixing in P2/P3: CO2 0.6 x 14.7 = 8.82, O2 0.6 x 0.5 + 0.4 x 20.9 = 8.66, sum 17.51;
   CO2 0.4 x 14.7 = 5.88, O2 0.4 x 0.5 + 0.6 x 20.9 = 12.74, sum 18.64.
3. `calc_out_T-AUD-528.txt` row 463/Q02: undiluted CO2 at lambda 1.05-1.15 derived 12.53-14.31.
4. Variant `C:/4DApp/recheck/scratch/T-AUD-575_variant.patch` (P0 and both P1 floors 0.0): gaslab pytest
   `1 failed, 297 passed, 3 skipped, 4 deselected` (test_lean_mixture_vacuum_leak_normalises); v7 base
   `20261212_141922` vs variant `20261212_142008`: the five P6 lines, `compared 314`. Reverted.
5. Probe `C:/4DApp/recheck/scratch/T-AUD-575_probe.py` at the base and with the variant: the P7 values.
6. Library: `lib_search.py query '"exhaust leak" CO dilution'` gives the "exhaust leak after cat" row (low CO, low
   CO2, low HC; research/lists/ev_s40.md, L0157), direction only. RULINGS W1513 (this CO 0.1-0.5 band) is PARTLY.

### Rulings and the tradeoff that lost ###
- A dilution edge on CO + CO2 separates a leak from a lean mixture; the implementer picks A or B in the plan. Lost:
  floor 0.0 alone (P6: L115 becomes a leak, a pinned test fails).
- The triangle gates stay (T-AUD-555). Lost: widening `sum_external_o2_max` for D60 (a 60 % air sample is no valid
  exhaust reading).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | variant: `1 failed, 297 passed` (the plan must keep L115) |
| step 2 | DEFERRED | `passed` after the edit |
| step 3 | SIMULATED | variant run: counts block printed |
| step 4 | SIMULATED | variant vs base: the five P6 lines, `compared 314` |
| step 5 | DEFERRED | four `CLAIMS OK` after R5 |
| step 6 | DEFERRED | `OK facts` after R5 |
| step 7 | DEFERRED | nothing for this row's files |

### Exclusivity ###
Edits gaslab code, ontology, wiki and the facts files. Not parallel with a slice row T-AUD-594..599 (facts build).

### Progress hook ###
T-AUD-575: EXHAUST_AIR_LEAK admits diluted CO < 0.1 via a CO+CO2 dilution edge; L115 stays lean. Plan first.

### Cold read ###
skipped, plan-gated: Plan REQUIRED; the plan review reads the spec.

### Correction history ###
(none)

- 2026-12-12: plan approved with corrections C1-C7 (`corrections/T-AUD-575_plan_correction_1.md`; Codex PROCEED AFTER CORRECTIONS).

### Second review ruling (2026-12-12 15:55 CET) ###

Codex gpt-6.2-sol: APPROVE WITH CORRECTIONS (`C:/4DApp/recheck/codex/T-AUD-575_review.md`).
- R2 "KeyError when a leak signature has no CO bound": re-derived and ruled no change. `_signature_matches`
  (unchanged since the published build) reads `signature[k]["min"]` for all six gas keys, so a signature without
  `co` already raises there; a test with the guard added still failed at that line. Every signature must carry all
  six bounds; the scenario is outside the data contract. No new row.
- R1, R3, R4, criterion 4: PASS. Accepted score 4.
