# T-AUD-136 — docs G19 code fix (Windows Cowork inline, 2026-12-06; triage T-AUD-103)

- `labs/comlab/comlab/core/fault_atlas_router.py:208` `ConfidenceScoring.bonus_on_dtc_match` `le=1.0` -> `le=0.5`
  (COMLab_LLD §8.1 cap; registry max 0.3 of 104 values, measured). CD0230 CD0354.
- Pins: `labs/comlab/tests/test_t_aud_136_bonus_cap.py` (field cap; 0.6 rejected). Suites: comlab 641, registry 559/5,
  dtclab 592, obdlab 557/2, wired 193.
- Second review: DeepSeek APPROVE (`recheck/codex/T-AUD-136_review.md`). Branch `fix/T-AUD-133`.
