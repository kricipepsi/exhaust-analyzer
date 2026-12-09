# REVIEW T-AUD-322 (inline, Cowork; tier 1)

**Verdict: ACCEPT, score 1, t=1/1.** Phase 7 fix, operator decision 2026-12-09 (`wikiaudit/DISPUTE_DECISIONS.md`):
EF-001/002/003 DEFINITIVE `lambda_perception_delta` edges +/-0.02 / +/-0.03 -> +/-0.05 (`registry/rules/ecu_fault.json`
lines 14, 74, 129, 137). No wiki line states these values (facts F0174, F0179, F0184, F0185 hold code claims only).

- Test: `test_lambda_perception_delta_definitive_only_on_obd_primary_rules` now pins +/-0.05 and names the
  RULINGS.csv anchors. comlab registry + tests: 972 passed, 5 skipped; apps/wired: 249 passed.
  `case_library.html` (rewritten by the suite) restored.
- Register: `check_code_claims --group comlab` was already FAIL 72 at the base (T-AUD-264/266 edited
  integration_shim.py after the T-AUD-138 resync). Resync from 3e0dc983: moved 70, changed 4 (these values), gone 2
  (the C9 counter lines merged into line 829; CK0266/CK0267 re-keyed to K0299 by hand, K0300 dropped). Now CLAIMS OK
  (778 candidates, 839 claims).
- RULINGS.csv: the four rulings set to OPEN (fixed; the +/-0.05 edge is S040's healthy tolerance, no source states
  it as a fault limit). `facts.py check` OK.

- Second review: Codex gpt-6.2-sol APPROVE WITH CORRECTIONS (`recheck/codex/T-AUD-322-325_review.md`, one embedded prompt for T-AUD-322/324/325). 2 Low upheld (tests could pass vacuously: CT-002 lookup, NS-002 stft range); correction 1 ee008592, comlab 972 passed.
