# T-AUD-184 — COMLab wiki 05 taxonomy and family count (docs, inline, Cowork, tier 1)

Branch `fix/T-AUD-184` from `fix/T-AUD-183`.

## Rulings
- Retire, not re-key: v2 `registry/rules/*.json` is keyed by rule id (87 rules, 16 families), not by fault node;
  the 30 v1 `ERR-*` nodes do not map one to one onto v2 rules, and a derived table would drift from the rule files.
  The taxonomy table and the gas-state routing map are marked RETIRED (v1, kept as history); a v2 family table
  (family, rule count, id range, generated from the rule files) replaces the "12 families" paragraph.
  Lost: re-key each v1 node to the nearest v2 rule (a domain mapping with no source; rules are conditions, not nodes).
- Family count: wiki 05 title, wiki 06 summary and relation line, wiki 00 index row now say 16 v2 families
  (adds charging_system, overheating, vacuum_leak, invalid_input; wiki 06 has no section for these 4).
- Wiki 05 NORMAL_OPERATION said HC <= 50 ppm, CO <= 0.5 %; the GASLab ontology (the source, T-GASA-17) says
  HC 0-35, CO 0.1-0.3, CO2 14.5-16.0. Aligned to the ontology and cited it. No code reads this page.
- Left: `graph/v2_current/GRAPH_REPORT.md` and `Vault/` are generated mirrors (old title stays until regenerated).

## VERIFICATION GATE
- All 3 frontmatters parse (yaml.safe_load). No .py reads the pages (grep: only the Vault mirror).
- comlab: 934 passed, 5 skipped; case_library.html restored; text only.
