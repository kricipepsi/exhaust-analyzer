# T-AUD-506 — authoring sidecar (Windows Cowork, 2026-12-11)

Input: the ledger row T-AUD-506 and RULINGS.csv W1671 (CONTRADICTED; fix value: CO < 0.5 % with HC > 100 ppm).
Re-tiered 2 -> 3 after the rehearsal (Verified context 3): the band change needs a resolution design. Opus 5.5 medium
headless (tier 3).

### Verified context ###
1. `gas_lab_ontology.yaml:536`: P0 (`nl -ba ... | sed -n 530,543p`, base 8da4f59f; 205fb9f9 changes no gaslab file).
2. Base gaslab: `286 passed, 2 skipped, 4 deselected in 12.53s` (Cowork, 2026-12-11, 8da4f59f).
3. Rehearsal: with only line 536 changed to `{ min: 0.0, max: 0.5 }`, the result was `3 failed, 283 passed, 2 skipped,
   4 deselected`. The failures:
   - `test_egr_dilution_overlaps_are_reported`: the pair with RICH_MISFIRE no longer overlaps.
   - `test_turbo_seal_submode_gated_on_forced`: the result was EGR_DILUTION_MISFIRE, where the test expects
     POA_SIGNATURE.
   - `test_collision_audit_no_unresolved_overlaps`: unresolved pairs COOLANT_LEAK_INTERNAL/EGR_DILUTION_MISFIRE and
     EGR_DILUTION_MISFIRE/IGNITION_MISFIRE.

   The edit was reverted (`git checkout --`).
4. `grep -rn 'requires_dtc\|dtc' labs/gaslab/gaslab --include=*.py` finds nothing: the gate is not consumed.
5. `rule_engine._matching_fault_candidates` skips `SAMPLE_INVALID` and `COOLANT_LEAK_INTERNAL` by name. These are
   grammar-gated faults.
6. IGNITION_MISFIRE signature: HC 1000-20000, CO 0.0-0.5, CO2 0-10, O2 3-22, NOx 0-50, lambda 1.0-2.5.
7. comlab `registry tests` at 205fb9f9: `1057 passed, 5 skipped` (Cowork, T-AUD-510 close).

### Rulings and the tradeoff that lost ###
- R1 per the RULINGS fix value. Lost: keep CO 1.5-15 (CONTRADICTED by a regulator handbook, and inconsistent with the
  signature's own lambda 0.97-1.03).
- Re-tier to 3 with Plan REQUIRED. Lost: tier 2, a blind band edit, because it makes an unconsumed gate decide
  classifications.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | R1 alone: 3 failed (Verified context 3); R2 must fix them |
| step 2 | RAN | 1057 passed, 5 skipped at 205fb9f9 |
| step 3 | DEFERRED | `passed`, no `failed` |
| step 4 | DEFERRED | counts block |
| step 5 | DEFERRED | per-case lines, then `compared 314` |
| step 6 | RAN | four `CLAIMS OK` at 205fb9f9 (T-AUD-510) |
| step 7 | RAN | `OK facts` at 205fb9f9 |
| step 8 | DEFERRED | nothing for this row's files |

### Exclusivity ###
Edits the gaslab wiki register and the facts files. No other row may write FACTS.csv while this row runs. Cowork's
inline rows of the same wave (513, 516) must not commit a facts rebuild before this row's commit 2.

### Progress hook ###
T-AUD-506: EGR_DILUTION_MISFIRE CO 1.5-15 -> 0-0.5 (W1671) + overlap resolution (plan-gated); register re-keyed.

### Cold read ###
Not run: Plan REQUIRED (the cold read runs only on a `Plan: NONE` row).

### Correction history ###
- 2026-12-11: plan approved (option a) with corrections C1-C5 from the Codex plan review (`C:/4DApp/recheck/codex/T-AUD-506_plan_review.md`, PROCEED AFTER CORRECTIONS). Rejected: the Codex proposal to narrow the validator exemption to EGR by name. The engine skips on the field, so a name key would let the test and the engine drift apart. Lost alternative: name-keyed.
