# ADR-0012: Retire the v1 triage path; the v2 registry is the only routing path

**Status:** Accepted (operator 2026-12-06: "retire v1 path")

**Context.** Two routing paths existed: the v1 `fault_atlas_router.execute_triage_loop` over
`global_fault_registry.json`, enriched from the Fault-Atlas KG (`config/kg/`), and the v2 registry shim
(`registry/integration_shim.py`). The operator ruled on 2026-12-06 to retire the v1 path.

**Decision.** Delete the v1 path. `FaultAtlasRouter.route()` delegates loading, pruning and scoring to the v2
registry shim, and the shim fills `fault_enrichment`. Deleted: `execute_triage_loop` and its helpers
(T-AUD-163), `global_fault_registry.json` (T-AUD-171), `fault_atlas_kg.py`, `schemas/kg.py` and the KG-only tests
(T-AUD-172), `config/kg/` (T-AUD-173), with the v1 tests (T-AUD-147, T-AUD-151 and later rows).

**Consequences.**
- ADR-0006 (registry and KG split) is superseded: there is no KG.
- ADR-0008 keeps its decision; ADR-0010 is superseded by this ADR (its v1 0.70 floor is gone; its catalyst-damage override stays live in `FaultAtlasRouter.route`; T-AUD-711). The `execute_triage_loop` host they name is gone.
- OBD and DNA fields whose only reader was the v1 loop have no reader (ADR-0003); T-AUD-183 removes them or
  wires them into v2.
- The Phase-5 load_state context modifier (enable_ctxmod) had no production setter and is removed (T-AUD-696, F-C1-8).

**References.** `COMLab_LLD.md` §0; `COMLab_HLD.md` §0; `COMLab_DLD.md` Status;
`apps/wired/audit_tasks/PROGRESS.md` rows T-AUD-147 to T-AUD-183.
