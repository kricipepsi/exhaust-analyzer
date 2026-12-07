# T-AUD-179 — v1 retirement in COMLab wiki 06 and 05 (docs 6/9, inline, Cowork, tier 1)

Branch `fix/T-AUD-179` from `fix/T-AUD-178`.

## Rulings
- Wiki 06: the 12 family consumers named `fault_atlas_kg.py (<family>.json)`; each family has a v2 rule file
  `registry/rules/<family>.json` (ls), so the consumers and the DEFINED_IN relation now name it. Frontmatter:
  implements -> the v2 rich_mixture rule file; KG consumer removed; the 3 drift guards are deleted files
  (`drift_guards: []`, as the HLD has); the source names its deletion.
- Wiki 05: its 30-node table is keyed by v1 `ERR-*` ids; no v1 id is in `registry/rules/*.json` (grep
  ERR-RM-001: 0). A note under the title says so; frontmatter, the registry note (F1 done) and the relation line
  name the deletions. Re-keying the table to v2 ids and the 12-vs-16 family count is domain work: new row
  T-AUD-184. Lost: re-key here (outside a mention fix, would need a domain survey).
- Nothing reads these pages (grep of .py/.yaml for the file names and COMWIKI-05/06: 0).

## VERIFICATION GATE
- grep fault_atlas_kg|config/kg|global_fault_registry|Stage C|kg_registry over both files: 6 lines, each naming
  the deletion. Both frontmatters parse (yaml.safe_load). comlab 376 passed; text only.

## Time
Branch reflog: cut 14:34:49; commit time is in the git log.
