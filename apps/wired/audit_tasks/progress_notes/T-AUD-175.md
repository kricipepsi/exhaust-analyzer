# T-AUD-175 — v1 retirement in COMLab_LLD.md (docs 2/9, inline, Cowork, tier 1)

Branch `fix/T-AUD-175` from `fix/T-AUD-150` (52cf6a6e).

## Rulings
- The LLD's §0 delta table is where the doc records code divergence, so the v1 retirement is one §0 paragraph
  (what was deleted, by which rows, what `route()` does now). The v1 design sections (§3.4, §6.5, §8.1, §8.2, §9.4)
  are marked RETIRED with the deleting row and kept as history; §6.4 gets a note naming its v1 parts.
  Lost: rewrite or delete those sections (the design record of the v1 path goes, for no reader gain).
- Removed as false now: §0 rows on FaultAtlasKG and on `RegistryRow`/registry file fields (8 rows; their subjects
  are deleted); deleted files in frontmatter `implements`/`drift_guards`, the §2 tree and the §9.2 test list.
- `tests/e2e/test_diagnostic_engine.py` (deleted in T-AUD-147, 896cf8e9) was not in the survey (no v1 term in its
  name): removed from `drift_guards` and the §2 tree, which now lists the real e2e files. The same stale name is in
  COMLab_BDD.md (T-AUD-177) and wiki/07_pipeline_stages.md (T-AUD-180): those rows must check it.
- §7.1: the delta engine is wired through `route()` with `enable_delta_v2` (fault_atlas_router.py:127, 462).
- `fault_atlas_router.py:52` section comment said "Registry row models (lld: §8.1)" over helpers; the models are
  gone. Comment re-labelled (comment only, no logic). Docs row: no second review (CLAUDE.md step 6).

## VERIFICATION GATE
- Script over the LLD: v1 terms (FaultAtlasKG, fault_atlas_kg, config/kg, global_fault_registry, USE_V2_REGISTRY,
  execute_triage_loop, Stage C, KGNode, KGFile, kg.py, TriageVerdict) outside the §0 note, §6.4 and RETIRED
  sections: 0 lines. Every `labs/...` path in the frontmatter exists (24 OK, 0 MISSING).
- No live code cites a retired section after the comment fix (grep §3.4|§6.5|§8.1|§8.2|§9.4: only
  vocabulary.py:361, which cites OBDLab_KG_Wiki §6.5, another doc).
- comlab 376 passed (test_t_aud_4q_no_projector reads the LLD); ruff clean. Text only: no corpus run.

## Time
Branch reflog: cut 14:25:45, commit 14:27:56 CET (3 min, rounded up). Reading the handoff and survey came before the cut and is not counted.
