# T-AUD-75 — G5a fix (Windows Cowork inline, tier 1, 2026-12-06; edits the T-AUD-74 ruling)

- `labs/comlab/comlab/config/kg/ecu_fault.json:14` (P054): "(typically ±25%)" -> "(OEM-specific, ±25 to ±35 %)".
  The first wording ("about ±25 to ±35 %") made the text 282 chars, past the 280 cap (`comlab/schemas/kg.py:55`);
  "about" removed, 276 chars.
- `ecu_fault.json:16` (P003/P004): "pegged at +20 to +25 %" -> "pegged beyond +25 %, at the OEM rail"; "pegged at
  -20 to -25 %" -> "pegged beyond -25 %, at the OEM rail".
- Only location of each pair (`n_locations` 1). No gate reads these texts; no test pins the old wording.
- Suites: comlab 614 passed; registry 557 passed, 5 skipped (`case_library.html` restored).
