# T-AUD-1020 plan correction 2 (Cowork, 2026-12-19) — RETHINK of R1, then Plan: APPROVED

The plan measured v7 122/274 -> 117/274: R1 as written lets a rule with NO GATING rows at all (SF-004, SF-008) fire on
NORMAL_OPERATION gas from one SUGGESTIVE row (SF-008 took 5 CF-002 cases). That is a wrong value: one trim above 10 %
on clean gas is not enough to call a sensor fault. The intent of R1 is narrower: a rule that makes no gas claim and
whose own GATING row (an ECT, a DTC) is met needs only one satisfied non-GATING row. Cowork spec defect.

## R1 (replaces the task's R1 expression)
In `_strict_support`, add, before the final return:

    # T-AUD-1020: a rule with no gas claim whose own (non-chemistry) GATING row is met
    obd_gate = not rule.chemistry_evidence and any(
        t == EvidenceTier.GATING and s and st not in ("none_present", "only_codes") for t, s, st in rows
    )

and make the final line `return len(sat) >= 2 or ((chem_gate or obd_gate) and len(sat) >= 1)`. Extend the docstring by
one sentence that says this and why. Change nothing else in the file.

## C1 withdrawn
With this R1, the `TEST-ONLY-CODES` rule in `test_t_aud_776_d1_nf_only_codes.py` has no GATING row, so
`test_e_only_codes_is_not_positive_evidence` passes unchanged. Do not edit that file. (Correction 1's re-pin is void.)

## R2 (re-read)
With this R1 the newly-firing set is the rules with no chemistry rows and at least one GATING row: CT-005, OV-001,
OV-002, OV-004, SF-007 (EF-001..003 as the plan read them). SF-004 and SF-008 (no GATING rows) are NOT affected.
Record the corrected table in the RESULT.

## R3 (adds one guard)
- (d) NEW guard: a synthetic rule with no chemistry rows, no GATING row, and one satisfied SUGGESTIVE OBD row, on
  NORMAL_OPERATION: assert `not _strict_support(...)`. Mutant: drop the GATING requirement from `obd_gate` -> (d) fails.
Keep (a), (b), (c) and their mutants.

## R4
Run v7 on BASE and after and report both lines (expected: no SF-008 steal; report what it is, never tune).

Plan: APPROVED with R1/R2/R3 as above. Second-model plan review not run: this correction replaces the plan's core
expression; the second model reviews the result.
