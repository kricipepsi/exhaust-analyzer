# T-AUD-122 — G7 texts (Windows Cowork inline, tier 1, 2026-12-06; split from T-AUD-83, sourcing `codeaudit/sourcing/G7.csv`)

- `labs/comlab/comlab/config/kg/sensor_fault.json:89` (P044, ERR-SF-004 step): "MAP should read 30–50 kPa" -> "about
  27–40 kPa at sea level (18–22 inHg ...)" (MOTOR: normal idle vacuum 18-22 in.-Hg).
- `labs/obdlab/wiki/OBDLab_KG_Wiki.md:1049` (P038 wiki side, OW0330): "Lower vacuum (45 kPa vs 30)" -> "Lower vacuum
  (about 54–74 kPa, 8–14 inHg, vs 27–40)" (OnAllCylinders: 8-14 inHg for incorrect valve timing).
- P037 wiki side (OW0304, 35 kPa) left: verdict CODE, the wiki side was not ruled wrong.
- Suites: registry 557 passed, 5 skipped; comlab 633 passed; obdlab 556 passed, 2 skipped; wired 193 passed.
