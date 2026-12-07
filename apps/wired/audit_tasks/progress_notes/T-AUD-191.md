# T-AUD-191 — COMLab wiki names removed fields/classes (docs slice 2/3, inline, Cowork, tier 1)

Branch `fix/T-AUD-191` from `fix/T-AUD-190`. Edits: `C:/4DApp/recheck/T-AUD-191/edit.py` (exact, count-checked).

## Rulings
- Wiki 02: the deleted checker leaves the frontmatter consumers; 8 OBD table rows marked removed (row
  intake/throttle/coolant: coolant stays, SF-006); the MAF-linearity, LTFT-cell, misfire-localisation and
  ECU-digital-lie sections RETIRED (kept as history); the vin_dna relation marks the deletion.
- Wiki 03: frontmatter implements/consumers/drift_guards drop the checker and its test; Core Entities consumers
  re-pointed (delta_engine, aggregator) or "none since T-AUD-188"; the VE-polymorph paragraph says COMLab no longer
  reads ve_pct.
- Wiki 13 and 08: one note under each forward-registered consumer table (these stay proposals; a graduating
  consumer re-adds its field); wiki 13 EP-COM-04 row -> FaultAtlasRouter.route. Wiki 06: the localiser is a proposal.
- Pre-existing defect fixed here (too small for a row, same file): wiki 13 frontmatter did not parse (unquoted
  `{README,proposals,entries}` glob in a flow list); the value is quoted.

## VERIFICATION GATE
- All 5 frontmatters parse (wiki 13 failed at HEAD too, now parses). comlab 920 passed 5 skipped. Text only.
