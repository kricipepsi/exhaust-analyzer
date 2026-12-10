# REVIEW T-AUD-376 — Windows Cowork, 2026-12-10 (inline, tier 1, oracle data)

**Verdict: ACCEPT (score 1).** v7 oracles CSV-068 and YAML-CSV68 (Ghost_Lean_DTC_False_Trigger) set to the corpus
no_fault form: `no_fault` / `OPTIMAL_HEALTH` / `insufficient_evidence` / 0.0-0.35, `oracle_source_ref` names the ruling.
- Ruling change during the row: T-AUD-368 ruling (c) measured NF-002 / 0.90-1.00, but the corpus guards
  (`v7/tests/test_oracle_repin.py::test_optimal_health_no_fault_untouched`: no_fault conf_max <= 0.5; the 16+2
  existing no_fault oracles are all OPTIMAL_HEALTH) define the no_fault oracle form. Lost: NF-002 / 0.90-1.00 (would
  rewrite the guard). The two cases left `SURFACE_DEFECT_IDS` (their family band no longer applies), with a comment.
- Yardstick `V3_YARDSTICK_2026-12-10-AUD376` (csv 1b06792a..., oracle subset 3bde8deb...), `ACTIVE_*` and
  `YARDSTICK_NAME` re-pointed.
Facts: apps/wired 200 passed; v7/tests 61 passed; corpus vs 20261210_100148: only the two cases move (fault_family and
state FAIL -> PASS, confidence PASS -> FAIL: the engine gives NF-002 at 0.96). Counts fault_family 93 -> 91, state
10 -> 8, confidence 132 -> 134, fault_code 175. The engine's high confidence on a no_fault verdict is row T-AUD-377.
