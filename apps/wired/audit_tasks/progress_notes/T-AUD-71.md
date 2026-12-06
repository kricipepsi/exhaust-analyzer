# T-AUD-71 — G4b fix, ERR-CF-004 dead-cat gas texts (Windows Cowork inline, 2026-12-06)

- Ruling (P079-P081, "ruled at the start of the fix row" per T-AUD-70): ERR-CF-004 is reached through GASLab
  CATALYST_OVERWHELMED, which `labs/gaslab/gaslab/resolution.py:541-568` assigns when dead at both idle and 2500 RPM:
  CO2 < 13.5 %, HC > 100 ppm, CO > 0.5 %, O2 > 0.5 % (GAS_WIKI §7.6). The texts' HC > 250 ppm, CO > 1.5 %, CO2 < 13 %
  had no source and reject real dead cats on healthy engines. Texts now state the GASLab test. Lost: the OVERWHELMED
  state vector (HC > 200, CO > 1.0, CO2 < 12), which describes engine overload, not a dead cat; triage P081 "WIKI"
  overruled, wiki vector unchanged. P047/P049 (pre-cat feed gas) UNSOURCED in T-AUD-70: unchanged.
- Edits (branch fix/T-AUD-71, 0c832c1 + correction commit): registry ERR-CF-004 ui_diagnostic_string; KG
  `catalyst_failure.json` mechanical_failure_mode and remediation step 1; pin test
  `labs/comlab/tests/test_t_aud_71_dead_cat_gas_texts.py`.
- Second review (ds-flash, `recheck/codex/T-AUD-71_review.md`): APPROVE WITH CORRECTIONS, 3 findings, all re-derived
  and applied: ui text lacked the O2 leg and "both speeds" scope; failure-mode text lacked CO2 and O2; pin test missed
  the old "CO2 below 13 %" wording. Correction hit the KG mechanical_failure_mode 280-char cap (289 -> load error, 195
  test failures); shortened to 271 ("conversion capability" -> "conversion", "O2 signal" -> "O2").
- Verification: comlab 645 passed, registry 559/5, v7 corpus changed 0 of 314; mutations (old UI wording added; "both
  idle and 2500 RPM" removed; HC 100 -> 250) each fail the pin test.
