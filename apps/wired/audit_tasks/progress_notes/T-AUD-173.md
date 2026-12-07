# T-AUD-173 — delete the v1 KG config and its JSON readers (inline, Cowork, tier 1)

Branch `fix/T-AUD-173` from `fix/T-AUD-172` (1b949919). Commit 148d769d (+ blank-line tidy).

## Rulings
- Tier 1 inline (lost: lane dispatch): deletions and two test halvings.
- Deleted: `labs/comlab/comlab/config/kg/` (14 files), `tests/unit/test_kg_population.py` (12),
  `tests/unit/test_t_coma_31_config_text_encoding.py` (30), `tests/test_t_aud_71_*` (2), `_116_*` (1), `_87_*` (1), `_91_*` (1).
  Lost for T-COMA-31: re-target the mojibake guard to `registry/rules` (a new guard, not retirement).
- `test_t_aud_95_g14_align.py`: `test_kg_texts_aligned` and its helpers go; `test_rules_aligned` stays.
- `apps/wired/tests/test_t_aud_61_*`: `test_stuck_rich_texts_say_085` reads only `registry/rules/sensor_fault.json`
  (one `0.85 V` there, so `>= 1`).
- `registry/tests/test_oil_no_kg_on_live_path.py`: `test_live_route_does_not_load_comlab_kg` goes (vacuous once the
  directory is gone); `test_oil_proposals_have_future_consumer` stays. Lost: keep a guard that cannot fail.
- `_skills/graph/4dlab-vault/assets/vault-map.comlab.yaml`: 14 list items naming deleted files removed (incl.
  `global_fault_registry.json`, deleted in T-AUD-171). No test reads the real map (the vault test seeds its own).
- The 5 oil nodes P_NEW_09..13 left with `config/kg/mechanical_wear.json`; `entries.yaml` COMLab-OIL-KG keeps its own
  `fault_nodes` list and `proposals.yaml` its proposal nodes (both read by the kept tests).

## VERIFICATION GATE
- Registry rules hold none of the old wrong values the KG text tests excluded (8 strings, count 0 each).
- `git grep` for `config/kg`, `FaultAtlasKG`, `fault_atlas_kg`, `KGNode` in .py/.yaml/.toml (Vault/, audit/ skipped):
  only the `entries.yaml` consumer naming `test_oil_consumption_kg.py` (a test file name).
- comlab `376 passed` (424 - 48), registry `558 passed, 5 skipped` (559 - 1), wired `193 passed`, ui `79 passed`;
  ruff clean; corpus `changed 0 of 314`, `family accuracy 223 of 314 (before 223)`, `gained 0 lost 0`.

## Time
ABSENT: the times first written here were typed, not read from the clock (session clock 12:55-13:34 CET for 170-150 together).

## Correction 1 (Codex gpt-6.2-sol review, APPROVE WITH CORRECTIONS)
- F1 Low not upheld: `registry/tests/test_oil_live_verdicts.py::test_rings_routes_to_mw001` routes the same input (HC 380, WORN_PISTON_RINGS) to MW-001.
- F2 Low upheld: test 61 now asserts `> 0.85 V` in the SF-003 description.
- F3 Low upheld: `implements: []`, `drift_guards: []` for 06_fault_atlas_families.md.
