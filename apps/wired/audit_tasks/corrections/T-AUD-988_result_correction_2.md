# T-AUD-988 correction 2: result revision (Cowork, 2026-12-16)

Implementer blocker record 02 (soft): the R2 closed-loop band (lambda <= 1.03, o2 <= 1.5, no high idle) captures the
labelled oil fixture MW-009 (GDI turbo, idle lambda 0.9998, o2 0.65): `apps/wired/tests/test_oil_cases.py` fails
(`'CF-001' == 'MW-009'`), and the gaslab-only Verification did not run it. Upheld; the gap is Cowork's R2.
Cowork simulation (in memory, `recheck/scratch/fam971/sim988_strict.py`): gating the whole box on a clearing high
idle still fails MW-009 (a near-normal idle has nothing to clear); excluding the closed-loop band gives apps/wired
`322 passed` and gaslab 3 failures (the two reachability probes and case a).

- **Ruling (binding).** The closed-loop band alone is not specific: a GDI reading at lambda <= `closed_loop_lambda_max`
  and o2 <= `closed_loop_o2_max` drops GDI_INTAKE_VALVE_CARBON, with or without a high-idle reading.
  GDI_INTAKE_VALVE_CARBON is claimed only in the deposit-misfire band with a clearing VALID high-idle reading.
  Lost: keep the closed-loop band (captures MW-009 and other mild-HC GDI cases from idle gas alone).
- **Tests.** Case (a) becomes: the closed-loop reading, GDI, with no high idle and with the (b) clearing high idle ->
  not GDI_INTAKE_VALVE_CARBON (rename the test to say so). `test_rule_engine_reachability.py::_collect_reachable`
  and `test_validators.py::test_chemical_signature_30_values_emit` get one high-idle-gated probe each (the (b)
  reading with its clearing `reading_high`, GDI DNA), labelled like the trim-gated probe. Do not add the value to
  `DEFERRED_UNREACHABLE`. Mutant: restore the closed-loop pass-through -> (a) fails.
- **Verification adds step 5:** `(cd apps/wired && PYTHONDONTWRITEBYTECODE=1 timeout -k 10 290 $PY -m pytest
  -p no:cacheprovider -q 2>&1 | tail -1)` -> `322 passed`.
- The `closed_loop_*` keys stay (they now mark the band that is excluded); update their YAML comments and the helper
  docstring to say so. Add commits; do not rewrite history. Update the note and RESULT.
