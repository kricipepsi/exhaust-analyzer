# T-AUD-210 — authoring sidecar (Windows Cowork, 2026-12-07)

Input: ledger row T-AUD-42 (VINLab code inventory; operator 2026-12-05), slice 2 of 2. Tier 2 (inventory by the
T-AUD-22g recipe): no survey, `Plan: NONE`.

### Verified context ###
1. **Group** `vinlab` added to `extract_code_candidates.py` (py `labs/vinlab/vinlab`, data `labs/vinlab/vinlab/data/years.csv`;
   a data entry may now be a single file) and `VK` to `check_code_claims.py` `PREFIX`. No VK id in any register (grep).
2. **P1** `files 8 candidates 168 auto_non_domain 47 to_classify 121` (extract on this branch).
3. **Regression of the extractor change:** the HEAD and the edited extractor give byte-identical `candidates_gaslab`,
   `_comlab`, `_rest` on the same tree (cmp). Both differ from the committed files: source drift, see T-AUD-211/212.
4. **Slices** (measured): cylinder_heuristic.py 60; decoder.py 17, years.csv 31, stress_rpm.py 8, models.py 2,
   horizon.py 2, switches.py 1 (61). This row: the-other-seven-files (61).

### Rulings and the tradeoff that lost ###
- **Scope = runtime package + years.csv.** The ledger's "43 py" counts tools/ (17), temp/ (11) and root loaders,
  which are build-time and not loaded by `decode()`. wmi.csv (13k rows) and vds_engine_map.csv (13k rows) are lookup
  tables of codes, not literals. Lost: the full 43 py (a build-time constant cannot reach a diagnosis).
- **same_as = W or VK only** (the checker's rule). The VINLab wiki comparison is T-AUD-44 (crosscheck recipe). Lost:
  teaching the checker VW ids (a tool change for one lab).
- **Two slices.** Lost: one 121-row row, and 20-30 slices (dispatch costs more than the work).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | header-only register: `CLAIMS FAIL 60 error(s)` (slice 1 scope), `CLAIMS FAIL 121 error(s)` (group) |
| step 2 | SIMULATED | header-only register gives 0 |
| step 3 | SIMULATED | no diff before work |

### Exclusivity ###
No other implementer runs.

### Progress hook ###
T-AUD-210: VINLab code claim register slice 2.

### Cold read ###
cold read 2026-12-07: skipped, plan-gated (tier 2, new spec, no contradiction grep hit).

### Correction history ###
(none)
