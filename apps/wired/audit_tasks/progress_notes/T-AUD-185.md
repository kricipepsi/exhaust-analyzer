# T-AUD-185 — proposal consumers name deleted symbols (inline, Cowork; re-tiered 2 -> 1)

Branch `fix/T-AUD-185` from `fix/T-AUD-184`.

## Rulings
- Re-tier 2 -> 1, inline: after the ruling the change is mechanical (4 yaml lines per file + one test helper);
  a lane dispatch costs more than the work. Second review kept (test code changes). Lost: lane dispatch.
- Survey (ast probe over both registers): entries.yaml has 4 dead consumers, not 3: COMLab-G
  (`_prune_candidates`), EP-OBD-17 (`_resolve_o2_sensor_fault`), both deleted in 471180d1 (T-AUD-163);
  EP-DTC-01 (`_evaluate_causality`, never defined); EP-COM-06 (`_discriminator_table`, live name
  `_load_discriminator_table`). proposals.yaml has the same EP-COM-06/OBD-17/DTC-01 three.
- EP-COM-06 -> `FaultAtlasRouter._load_discriminator_table` (the live loader of the same table).
- COMLab-G, EP-OBD-17, EP-DTC-01 are `status: proposed` with no v2 home: consumer -> `FaultAtlasRouter.route`
  (the v2 entry point a graduation would extend), each with a yaml comment naming the old symbol and why.
  Lost: a new "no consumer" value (would need a schema/format change in the test and both readers).
- Test: `symbol_defined()` resolves "Class.member" / "name" with ast (module-level def/class/assign, then members
  of that class). entries.yaml check now asserts it; new `test_proposals_yaml_python_consumers_defined` checks the
  `.py:` consumers of proposals.yaml (task-id and yaml consumers skipped).
- Coupling: proposals.yaml EP-COM-04, EP-OBD-IN-05, EP-OBD-IN-08 name `ECUHardwareChecker`; T-AUD-188 deletes it
  and must re-point them (the new test will fail otherwise).

## VERIFICATION GATE
- test_vocabulary_sae_iso_conformance.py: 4 passed; with the yaml change stashed: 2 failed (both new checks).
- comlab: 935 passed, 5 skipped; ruff clean; case_library.html restored.

## Correction 1 (Codex gpt-6.2-sol: APPROVE WITH CORRECTIONS, `recheck/codex/T-AUD-185_review.md`)
- MEDIUM upheld: a bare `ast.AnnAssign` (`x: T`) binds nothing; now only an annotated assignment with a value counts.
- LOW rejected: tuple/starred assignment targets; no consumer uses one (minimum code, rule 3).
- comlab 935 passed, 5 skipped after the correction; ruff clean.
