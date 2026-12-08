# T-AUD-216 — authoring sidecar (Windows Cowork, 2026-12-07)

Input: ledger row T-AUD-44 (VINLab code ↔ wiki; operator 2026-12-05), slice 2 of 2. Dependencies T-AUD-42/210
(code register) and T-AUD-43 (wiki register) are done. Tier 2 (the T-AUD-36 recipe): no survey, `Plan: NONE`.

### Verified context ###
1. **Draft** (Cowork, commit `8e9fe18` on `fix/T-AUD-44`): ` -I crosscheck.py draft --code claims_vinlab.csv
   --wiki $ALL --closing C:/4DApp/external_research/wiki_claims_closing.csv --out crosscheck_vinlab.csv` →
   `DRAFT crosscheck_vinlab.csv {'RULE': 117, 'MATCH': 1}` ($ALL = the seven wiki registers of the Verification).
2. **Slices** (measured on the draft): VK0001-VK0060 59 RULE (all cylinder_heuristic.py, 59 RULE_OF_THUMB, 57 no
   wiki link, 2 suspect); VK0061-VK0121 58 RULE (45 LEGAL_LIMIT, 9 INTERNAL_PARAMETER, 3 RULE_OF_THUMB,
   1 PHYSICAL_CONSTANT; 57 no wiki link, 1 suspect). This row: VK0061-VK0121, 58 RULE, 0 left after it.
3. **Task text** generated from the accepted T-AUD-36 body (`recheck/T-AUD-45/gen_xcheck_tasks.py`, each
   substitution asserted once); no OBDLab path, RK id or claims_rest reference left (asserted).

### Rulings and the tradeoff that lost ###
- **No --prefix**: claims_vinlab.csv holds only VINLab. Lost: nothing.
- **Two slices by id range** (one file group each). Lost: one 117-row row (past the size limit).
- **Slice 2 counts step 2 against `fix/T-AUD-44`** (slice 1's rulings committed). Lost: the draft sha, which would
  count slice 1's changed rows as this slice's.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | on the draft: `crosscheck.py check` lists 117 `verdict 'RULE'` errors, 0 others |
| step 2 | SIMULATED | no diff against the base before work |

### Exclusivity ###
No other implementer runs.

### Progress hook ###
T-AUD-216: VINLab code ↔ wiki crosscheck slice 2 (VK0061-VK0121).

### Cold read ###
cold read 2026-12-07: skipped, plan-gated (tier 2, new spec, no contradiction grep hit).

### Correction history ###
(none)
