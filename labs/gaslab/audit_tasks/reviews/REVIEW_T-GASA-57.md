# REVIEW T-GASA-57 (CAM_MAP rich-CO floor: no co_high_idle override; Cowork 2026-12-10)

**Verdict: ACCEPT, score 2, t=1/1.** Opus 5.5 medium headless. Commits `03c8a61f` (code, tests, vocab), `39d72a5e`
(registers), `2e6d427e` and `29fb3f43` (note, blocker record, RESULT), all on `audit-T-GASA-57`. Codex second review
APPROVE (`reviews/CODEX_T-GASA-57.md`, 7 cited checks, 0 findings).

## Facts re-derived (Cowork re-ran every step)
- Diff matches R1-R4: `_rich_co_ceiling` deleted; both callers use `_CAM_MAP_CO_FLOOR_2500` (1.5); CHI-1 test renamed
  and asserts the floor in both directions (co_high_idle 2.0 / CO 1.8 kept; 0.3 / CO 1.0 dropped); vocab §11 row in
  both copies; rule 7 re-worded.
- gaslab `286 passed, 2 skipped, 4 deselected`; wired `209 passed`; v7 `changed 0 compared 314`; four `CLAIMS OK`;
  `OK facts` (counts unchanged); ruff clean; tree clean; no `_rich_co_ceiling` in `labs/gaslab/gaslab` or `tests`.

## Hand-back B33 (3 soft findings, all upheld as author defects; implementer's choices accepted)
1. Rule 7's ruled text omits `rule_engine._coc_adjust_normal_bounds`, which also reads confidence (and §11 line 487
   says "at any confidence" while that code gates on HIGH, pre-existing).
2. Criterion 2's grep scope included docs and the ledger; met for code and tests. ADR/DLD/LLD still describe the
   removed helper.
3. Wiki claims W1352/W1354 (2500 rpm) sit on lines that no longer state it.
All three -> T-GASA-59 (Cowork, docs).
