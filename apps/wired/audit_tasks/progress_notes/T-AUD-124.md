# T-AUD-124 — G8 texts (Windows Cowork inline, tier 1, 2026-12-06; split from T-AUD-85, ruling T-AUD-84)

- `labs/comlab/registry/rules/mechanical_wear.json:133` (P087, MW-004 description): "severely depressed CO2 (<12%)"
  -> "slightly low CO2" (WORN_ENGINE gate CO2 13.0-16.0; wiki "slight decrease"). Description only, no rule value.
- `labs/comlab/comlab/config/kg/mechanical_wear.json:189` (P097, ERR-MW-007): "HC normal to moderately elevated
  (150-500 ppm)" -> "HC high (> 500 ppm)" (POA_SIGNATURE gate HC >= 500).
- `labs/comlab/comlab/config/global_fault_registry.json:878` (P098, ERR-CT-003, CAM_TIMING_RETARDED_MAP entry only):
  "HC 1000-3000 ppm with mild rich lambda." -> "HC 400-1200 ppm with rich lambda (0.75-0.88).". The second
  ERR-CT-003 entry (VVT_FAILURE, `:1521`) keeps its text: that state's gate allows HC 0-20000 and λ 0.5-2.5.
- Suites: registry 557 passed, 5 skipped; comlab 633 passed; wired 193 passed.
