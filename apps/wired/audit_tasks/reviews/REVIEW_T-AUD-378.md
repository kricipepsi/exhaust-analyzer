# REVIEW T-AUD-378 — Windows Cowork, 2026-12-10 (inline, tier 1, oracle data + guard + wiki sentence)

**Verdict: ACCEPT (score 1).** Per the T-AUD-377 ruling (health is certified by NF-001/NF-002; wiki
`09_calibration_confidence.md:79`):
- `apps/wired/v7/data/cases_petrol_v7.csv`: the 20 no_fault oracles take fault_code NF-001 (NF-002 for CSV-068 and
  YAML-CSV68, the lone false lean DTC) and confidence 0.90-1.00; `oracle_source_ref` names the ruling.
- `apps/wired/v7/tests/test_oracle_repin.py::test_optimal_health_no_fault_untouched`: asserts code NF-001/NF-002 and
  conf_min >= 0.9 (was conf_max <= 0.5); module docstring item 5 updated.
- `labs/comlab/wiki/06_fault_atlas_families.md:111-112`: no_fault is certified by NF-001/NF-002; OPTIMAL_HEALTH is only
  the abstaining sentinel when no row scores (no register line moved: comlab-wiki and repo-docs dry runs 0/0/0).
- Yardstick `V3_YARDSTICK_2026-12-10-AUD378` (csv 1b7c55ff..., oracle subset 6b359eae...).
Facts: v7/tests 61 passed; apps/wired 200 passed; comlab 1002 passed, 5 skipped; comlab wiki/docs CLAIMS OK; code claims
OK x4; OK facts. Corpus: 20 cases move, 17 FAIL -> PASS (code and confidence), 2 (CSV-068, YAML-CSV68) code and
confidence FAIL -> PASS but still FAIL on another dimension, 1 (EXT-216) confidence only (real SF-002
misclassification). Counts: fault_code 175 -> 156, confidence 134 -> 114; fault_family 91, state 8 unchanged.
Not a refit: the oracle form came unsourced with the initial import (T-AUD-377 Q4); the engine form is documented.
