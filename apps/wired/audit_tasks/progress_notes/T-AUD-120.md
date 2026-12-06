# T-AUD-120 — v1 registry repeated fault_ids (Windows Cowork inline, 2026-12-06; survey + ruling, no code change)

Survey: `recheck/scratch/T-AUD-120_survey.md` (evidence-verifier, haiku); key lines re-checked by Cowork.
- The 8 entries in `labs/comlab/comlab/config/global_fault_registry.json` are variants, not copies:
  ERR-CT-003 :870 CAM_TIMING_RETARDED_MAP / :1515 VVT_FAILURE; ERR-LC-004 :1042 LEAN_MIXTURE / :1077 LEAN_MISFIRE;
  ERR-MF-002 :1291 IGNITION_MISFIRE / :1485 RICH_MISFIRE; ERR-SF-001 :1568 / :1592 both NORMAL_OPERATION but
  `perception_flag` O2_SENSOR_BIASED_HIGH vs O2_SENSOR_BIASED_LOW (and matching texts).
- Readers: the v1 router (`fault_atlas_router.py` `_load_registry`) keeps the list and matches per row, so every
  variant stays reachable. The KG keys one node per id (4 nodes), which is the shared headline, by design.
  The only by-id dict is `apps/wired/fl_tasks/capture_upstream_evidence.py:77-83` (T-FL-2, a finished one-off
  capture, report 2026-06-30): it keeps the last variant per id. Classified too small: the tool is done and no
  live path calls it.
- v1 is off the default path (`USE_V2_REGISTRY` defaults to "1").
- Ruling: no change. Lost alternative: rename the variants to unique ids (touches the KG, v1 tests and the routing
  tags for no behaviour change on either path).
