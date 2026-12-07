# T-AUD-176 — v1 retirement in COMLab_HLD.md (docs 3/9, inline, Cowork, tier 1)

Branch `fix/T-AUD-176` from `fix/T-AUD-175` (dc8311be).

## Rulings
- Same pattern as T-AUD-175: one §0 paragraph names what was deleted and what Stage B is now; §4.3, §5.4, §5.5
  marked RETIRED; §4.2 and §5 get a note. §5 is not retired whole: the v2 shim still fills `fault_enrichment`
  (`labs/comlab/registry/integration_shim.py:1380`), so §5.2's output field set is live. Lost: retire §5 whole.
- Live text fixed: §1 sentence (flat registry + passive KG), non-goals line, §2 diagram (stage B, stage C removed),
  §3 items 3-4, §5.2 `fault_id` source cell, §8 tree (kg.py, fault_atlas_kg.py, global_fault_registry.json, kg/
  removed; delta_engine "Phase 5" -> rank boost; router "~L1845" -> `route()`), §9 rule 3, §10 KG schema_version.
- History kept: the v1.0 -> v2.0 changelog (lines 33-40), §11 (what was kept from COMLabDesign.md), §12 resolutions
  (one sentence added: items 2-3 later retired).

## VERIFICATION GATE
- Scan for FaultAtlasKG|fault_atlas_kg|config/kg|global_fault_registry|execute_triage_loop|Stage C|KGNode|KGFile|
  kg.py|Knowledge Graph|Phase 5|L1845 outside RETIRED sections: only the §0 note, §1 (names the retirement), the
  changelog, §4.2 v1 steps (under its note), §5 heading and §5.1 (under the §5 note), §10 (marked retired), §11, §12.
- comlab 376 passed; text only.

## Time
Branch reflog: cut 14:28:36; commit time is in the ledger commit.
