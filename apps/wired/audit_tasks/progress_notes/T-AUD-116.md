# T-AUD-116 — G2 fix, gate part (Windows Cowork inline, 2026-12-06)

- Re-tier: the survey showed a value change fixed by a sourced ruling (T-AUD-64), no construction. Done inline with a
  corpus rehearsal and a second review. Lost: an Opus dispatch (costs more than the 4-file change).
- State ruling: ERR-CF-004 is the dead catalyst (`dead_catalyst_hc_nox_breakthrough`); CATALYST_OVERWHELMED is its GASLab
  tailpipe state. Wiki `:752` "catalyst overwhelmed" 0.6-0.8 V sits in profile RICH_MIXTURE (rich feed) = ERR-CF-001.
- Edit (commit 59baea6, branch fix/T-AUD-116): `global_fault_registry.json` ERR-CF-004 o2_b1s2_v IN_RANGE [0.4,0.5] ->
  [0.1,0.9] (sourced: downstream mirrors upstream 0.1-0.9 V); ui text and KG `catalyst_failure.json:87` "flat ~0.45 V"
  -> "mirrors the upstream switching (0.1-0.9 V)"; REGISTRY_AUDIT.md:97 and 2._Rule_Inventory.md:259; pin test
  `labs/comlab/tests/test_t_aud_116_dead_cat_o2_gate.py` (mutations 0.9->0.5 and the old KG text each fail it).
  Lost: drop the gate (larger routing change).
- Verification: comlab 643 passed; registry 559/5; v7 corpus changed 0 of 314 (`recheck/T-AUD-116/before.json`,
  `after.json`).
- Second review (ds-flash, `recheck/codex/T-AUD-116_review.md`): APPROVE WITH CORRECTIONS. Finding re-derived: at
  o2_b1s2_v = 0.60 exactly, ERR-CF-001 (`GREATER_THAN 0.6`) misses and ERR-CF-004 matches. Ruling: real, but the
  defect is ERR-CF-001's strict bound against the wiki's inclusive 0.6-0.8 V (pre-existing; before this row 0.60 matched
  nothing). New row T-AUD-141. Router-level test request declined: the config pin plus existing IN_RANGE tests cover it.
