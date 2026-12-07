# T-AUD-132 — G12 fix (Windows Cowork inline, 2026-12-06; ruling T-AUD-94; P011)

- `labs/comlab/registry/integration_shim.py` v2 winner path: `confidence_rating = "HIGH_ASSURANCE" if clamped_score
  >= 0.70` -> `>= 0.80` (wiki CW0375, = ABSTAIN_FLOOR); the comment now names the v1 constant as a v1 routing floor.
  Empty-winner branch and v1 `MIN_CONFIDENCE_THRESHOLD` unchanged.
- Impact sweep: only `apps/wired/v7_tasks/reports/V7_CONF_DECISION_2026-06-30.md:135` names 0.70 (a dated report,
  left as a record).
- Pin: `labs/comlab/registry/tests/test_t_aud_132_assurance_label.py`. Suites: registry 559/5, comlab 637, wired 193.
- Second review: DeepSeek APPROVE (`recheck/codex/T-AUD-132_review.md`). Branch `fix/T-AUD-94`.
