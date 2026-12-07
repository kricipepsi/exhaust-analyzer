# T-AUD-195 — COMLab idle-RPM docs (inline, Cowork; tier 1, docs)

Branch `fix/T-AUD-195` from `fix/T-AUD-131`. The COMLab slice of T-AUD-131.

## Edits
- `labs/comlab/docs/Vocabulary/OBD_VOCABULARY.md`: the same nine band edits as T-AUD-131 made in the OBDLab copy
  (§3.1 high idle per vehicle / 2500-3000 / floor 2000 with EU sources; §3.2 stress chain and examples; §3.3 rows;
  BP paragraph as history; MAF row; Virginia source marked). The band sections were equal to the OBDLab text (each
  replacement matched once).
- `SEMANTIC_CONTRACT.md` §6.5: the derivation sentence and the examples (in place of the per-Euro table).
- No cold/fast-idle state in either file (grep: none).

## Ruling
- `Vault/_vocabulary/*` not edited: the Vault is a generated mirror (handoff 1512, "What to distrust"); editing a
  mirror by hand would drift from its generator. Lost: a current Vault until it is regenerated.

## VERIFICATION GATE
- comlab `tests registry`: `920 passed, 5 skipped` (docs only).

## Time
phase | minutes
---|---
edit + verify | 5
