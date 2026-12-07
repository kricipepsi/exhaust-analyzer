# T-AUD-182 — v1 retirement in config text (docs 9/9, inline, Cowork, tier 1)

Branch `fix/T-AUD-182` from `fix/T-AUD-181`.

## Rulings
- entries.yaml COMLab-B and COMLab-DELTA consumers: `FaultAtlasRouter.route` (the live readers are
  `enable_ctxmod`, fault_atlas_router.py:369, and `enable_delta_v2`, :462); COMLab-DELTA description re-pointed.
  symptom_prior.yaml and tag_discriminator.yaml consumer comments: `route()` (prior table :365-372,
  `_discriminator_families` :441).
- Left as is: the U-OIL-KG-1 future_consumer strings (entries 112-175, proposals 122-166) are the oil plan's own
  wording, untouched per the T-AUD-172 ruling. registry/rules/catalyst_failure.json:317 is a false survey hit
  ("freeze-frame"); no rule data changed.
- Found: the consumer test (`test_vocabulary_sae_iso_conformance.py:300`) checks only that the file exists, so
  three more consumers name deleted or absent router methods (COMLab-G `_prune_candidates`, EP-OBD-17
  `_resolve_o2_sensor_fault`, both deleted in 471180d1; EP-DTC-01 `_evaluate_causality`, in no file or history).
  Re-pointing them needs a v2 reader survey: new row T-AUD-185 (with the test fix). Lost: guess the readers here.
- No runtime path reads entries.yaml (grep: one test, test_oil_no_kg_on_live_path.py); the other two edits are
  comments. No corpus run needed.

## VERIFICATION GATE
- grep execute_triage_loop over comlab/config: 4 lines, each naming route() and the deletion. 4 YAML files parse.
- comlab 376, registry 558 (5 skipped), wired 193 passed; case_library.html restored.

## Time
Branch reflog: cut 14:39:03; commit time is in the git log.
