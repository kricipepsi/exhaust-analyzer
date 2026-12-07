# T-AUD-177 — v1 retirement in COMLab_DLD/PRD/BDD and CROSS_LAB_DEPENDENCIES (docs 4/9, inline, Cowork, tier 1)

Branch `fix/T-AUD-177` from `fix/T-AUD-176`.

## Rulings
- DLD (no §0 table): one v1 note under Status. Removed rows that state v1 files as live (§2.1 registry and KG
  memory rows, §3 Stage C latency, §5.2 Stage C event, §11.1 two KG failure rows, frontmatter fault_atlas_kg.py,
  §14 config/kg). §1 target 2 now names `comlab/config/`. §2.2 breakdown: v1 registry and kg/ lines, the 12-family
  paragraph and the KG-node headroom paragraph removed; total re-measured: 59,834 bytes, 8 tracked files
  (`git ls-files comlab/config | xargs du -cb`). §4 and §7.1 get a one-line v1 note (their steps stay as
  history; the §7 script was never built, T-AUD-18c). §9.2 RETIRED.
- PRD §5.3: v2 gives up to 5 runtime siblings, `source="runtime"` only (`_build_v2_differential_siblings`,
  fault_atlas_router.py:279); the editor-curated and KG click-through bullets were v1. §8.1/§8.2 name
  `registry/rules/`; §13 Q5 names `fault_enrichment`.
- BDD: KG feature RETIRED (its three test files are deleted); the degradation feature no longer names
  `e2e/test_diagnostic_engine.py` (deleted in T-AUD-147; found by T-AUD-175).
- CROSS_LAB DEP-14: names the deleting row of the v1 path. Line 10 ("stage cannot close") is a false survey hit.

## VERIFICATION GATE
- grep FaultAtlasKG|fault_atlas_kg|config/kg|global_fault_registry|execute_triage_loop|Stage C|stage_c|KGNode|
  kg fault_ids|test_diagnostic_engine|KG enrichment over the 4 files: only the DLD note, DLD §4 phases 2b-3 and §7.1
  steps (under their v1 notes), DLD §9.2 (RETIRED), PRD 315 and BDD 216-217 (name the retirement), DEP-14.
- comlab + wired 569 passed (wired tests read these docs); text only.

## Time
Branch reflog: cut 14:30:26; commit time is in the git log.
