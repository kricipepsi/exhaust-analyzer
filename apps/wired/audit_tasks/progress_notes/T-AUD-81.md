# T-AUD-81 — G6 fix (Windows Cowork inline, tier 1, 2026-12-06; edits the T-AUD-80 ruling)

- `labs/gaslab/wiki/05_fault_atlas_part_a.md:44` (P064, W0411): RICH_MIXTURE "λ < 0.95" -> "λ < 0.97".
- `labs/comlab/comlab/config/kg/ecu_fault.json:175` (P065, ERR-EF-007): "lambda < 0.98" -> "lambda < 0.97".
- `labs/comlab/comlab/config/kg/lean_condition.json:197` (P086, ERR-LC-010): "excess air (lambda > 1.02)" ->
  "excess air (lambda ≤ 1.03)". The ruling's wording ("slight excess air (lambda up to about 1.03)") made the text
  297 chars, and "(lambda up to 1.03)" 284, past the 280 cap (`comlab/schemas/kg.py:55`): 195 comlab tests failed.
  "≤" keeps it at 280.
- Suites: registry 557 passed, 5 skipped; comlab 629 passed; wired 193 passed; gaslab 280 passed, 2 skipped.
- Not touched: other kg texts quoting λ 0.98 / 1.02 for other faults (`catalyst_failure.json:186`,
  `lean_condition.json:221`) are not G6 pairs.
