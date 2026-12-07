# T-AUD-180 — v1 retirement in the remaining wiki pages (docs 7/9, inline, Cowork, tier 1)

Branch `fix/T-AUD-180` from `fix/T-AUD-179`.

## Rulings
- comlab wiki 07: Stage C body says retired (ADR-0012); the v2 shim fills `fault_enrichment`; diagram, relations
  and entity consumer name `registry/integration_shim.py`. Frontmatter: fault_atlas_kg.py out of implements,
  source names its deletion, `test_diagnostic_engine.py` out of drift_guards (deleted in T-AUD-147).
- comlab wiki 00: companion, live-registry wording, frozen-graph note, relations and entities now name
  `registry/rules/*.json` and `registry/integration_shim.py`.
- comlab wiki 02, 03, 08, 12 and symptomlab wiki 02: one line each re-pointed or marked done (F1).
  COMLab-B's live reader is `route()` with `enable_ctxmod` (fault_atlas_router.py:128, 369). The same stale
  consumer string is in proposals entries.yaml:213: T-AUD-182 (config text) must fix it.
- dtclab wiki 09: the `POA_HISTORY` tag injection lived only in the v1 loop. No v2 rule file, no shim code reads
  `POA_HISTORY` (grep: only enum definitions in schema_v2.py and vocabulary.py). The consumer line says so.
  No behaviour change today (no v2 rule reads the tag); whether v2 needs POA routing is domain work for T-AUD-184's
  survey or a later row. Lost: register a code row now (no failing case is known).
- wiki 09_calibration_confidence:42 ("fusion-stage calibrator") is a false survey hit.

## VERIFICATION GATE
- grep fault_atlas_kg|config/kg|global_fault_registry|execute_triage_loop|Stage-C|KGNode|test_diagnostic_engine over
  the 8 files: 10 lines, each naming the deletion. Frontmatters of 07, 00, dtclab 09 parse.
- comlab 376, dtclab 592, symptomlab 72 passed; text only.

## Time
Branch reflog: cut 14:36:09; commit time is in the git log.
