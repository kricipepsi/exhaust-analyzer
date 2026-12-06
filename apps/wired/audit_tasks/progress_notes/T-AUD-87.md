# T-AUD-87 — G9 texts (Windows Cowork inline, tier 1, 2026-12-06; ruling T-AUD-86, P055 P056)

- `labs/comlab/comlab/config/global_fault_registry.json` ERR-NS-004 and ERR-NS-002 `ui_diagnostic_string`:
  "CO2 depressed (3-6 %), O2 high (12-18 %), lambda lean (1.20-1.50)" -> "CO2 depressed (5-8 %), O2 high, lambda lean".
- `labs/comlab/comlab/config/kg/non_starter.json` ERR-NS-004 headline "CO2 depressed (4 %), O2 high (16 %), lambda
  lean (1.35)" -> "CO2 depressed (5-8 %), O2 high, lambda lean"; ERR-NS-002 headline "depressed CO2 (3-6%), high O2
  (12-18%)" -> "depressed CO2 (5-8 %), high O2". KG headline lengths after: max 280 (cap 280).
- `Vault/` copies left: archive, not loaded.
- Pin: `labs/comlab/tests/test_t_aud_87_cranking_co2_text.py` (fails on the base, passes after).
- Suites: comlab 634 passed; registry 558 passed, 5 skipped; wired 193 passed.
