# T-AUD-190 — COMLab design docs name removed fields/classes (docs slice 1/3, inline, Cowork, tier 1)

Branch `fix/T-AUD-190` from `fix/T-AUD-189`. Split strictly (2026-12-07): 190 design docs, 191 wiki, 192 skills +
OBDLab docs.

## Rulings
- Pattern as T-AUD-175..182: live claims re-pointed or marked removed; retired sections kept as history with a
  RETIRED heading. Edits: `C:/4DApp/recheck/T-AUD-190/edit.py` (exact, count-checked).
- LLD: frontmatter drops the deleted checker + test paths; drift-table rows, tree line and the OBDLiveDataPayload
  block marked; history note gains a T-AUD-186/187/188 line; §6.7 RETIRED. HLD: two checker mentions marked
  deleted; the §-decision history table (line 775) stays as history. BDD: VE scenario and ECU feature RETIRED.
  CROSS_LAB: one note under the DEP table (DEP-6/7/9/11/12 COMLab side removed; OBDLab still emits).
  SEMANTIC_CONTRACT: example JSON comments, the §-table row, §6.7 RETIRED, the fusion-fields row.
  OBD_VOCABULARY: ve_pct/ve_validity/o2_failure_mode rows -> removed; maf_status/map_status rows too (dropped in
  T-AUD-4p, same table, same wrong claim).
- ADR-0001 line 20 (`ve_pct` as an example of a fused input) left: accepted ADRs are not edited (ADR README rule);
  the example is history and makes no consumer claim.

## VERIFICATION GATE
- LLD/HLD/BDD frontmatter parse; comlab 920 passed 5 skipped; wired 193; obdlab 557 passed 2 skipped
  (test_dna_view reads OBD_VOCABULARY/SEMANTIC_CONTRACT anchors). Text only.
