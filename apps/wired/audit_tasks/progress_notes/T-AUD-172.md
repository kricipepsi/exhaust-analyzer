# T-AUD-172 — delete the v1 FaultAtlasKG module and KG-only tests (inline, Cowork, tier 1)

Branch `fix/T-AUD-172` from `fix/T-AUD-170` (57626a64). Commit 494254d8.

## Rulings
- Tier 1 inline (lost: lane dispatch): deletions plus one moved test class; the dispatch would cost more than the work.
- `test_kg_registry_consistency.py`: Audits 1-4 (5 tests) use the KG and go; Audit 5 `TestChemicalSignatureGuard`
  (no KG) moves verbatim to `tests/e2e/test_chemical_signature_surface.py`. Lost: keep the old file name for one class.
- `entries.yaml` `COMLab-OIL-KG` consumer named `fault_atlas_kg.py:FaultAtlasKG.resolve`; the conformance test
  `test_vocabulary_sae_iso_conformance.py::test_proposals_registry_conformance` needs an existing file. Re-pointed to
  a reader, `test_oil_consumption_kg.py:test_t_oil_3_proposal_registers_new_oil_fault_families` (precedent
  `EP-COM-15` names a test). Lost: delete the entry (decides the oil_consumption ledger's U-OIL-KG-1 plan from here).
- Stale docstrings fixed: `response.py` `FaultEnrichment` (now `FaultAtlasRouter.route()`), `test_oracle_repin.py`
  `test_corpus_validates` (load_corpus.py has no KG reader).

## VERIFICATION GATE
- `git grep -E "fault_atlas_kg|FaultAtlasKG|schemas\.kg|KGNode|KGFile" -- '*.py' ':!Vault' ':!audit'`: only 3 comments in
  `test_kg_population.py` (lines 113-115, T-AUD-173 deletes that file).
- Collected before: test_fault_atlas_kg 11, test_kg_schema 8, test_kg_registry_consistency 6 (5 KG), test_oil_consumption_kg 2 (1 KG).
- comlab `424 passed` (449 - 25), wired `193 passed`, ui `79 passed`, `test_oracle_repin.py` `8 passed`,
  comlab registry `559 passed, 5 skipped`; ruff clean on the 4 edited .py files; corpus `changed 0 of 314`,
  `family accuracy 223 of 314 (before 223)`, `gained 0 lost 0`.

## CODE REVIEW
- `audit/scratch` probes (D2, P4) import the deleted module: frozen evidence, not collected by any suite.
- `_skills/graph/4dlab-vault/assets/vault-map.comlab.yaml` still lists the deleted paths: T-AUD-173.

## Time
ABSENT: the times first written here were typed, not read from the clock (session clock 12:55-13:34 CET for 170-150 together).

## Correction 1 (review T-AUD-172-R, Hydrogen high, APPROVE)
- F1 Low upheld: `response.py:110` and `:141` KG wording fixed.
- F2 Low upheld (note text): `registry/tests/test_oil_no_kg_on_live_path.py:82` also reads `COMLab-OIL-KG`; the consumer pointer stays valid.
