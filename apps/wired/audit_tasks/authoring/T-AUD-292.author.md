# T-AUD-292 — authoring sidecar (Windows Cowork, 2026-12-09)

Input: T-AUD-288 (registered in handoff 20261209_1048: rule the class of the D:/4DLab outside documents), split
strictly into the tool row T-AUD-288 (accepted inline, commit 1bb873d7) and four ruling slices T-AUD-289..292. Tier 2.

### Verified context ###
1. Slice T-AUD-292: 26 documents — `grep -c '^T-AUD-292,' labs/gaslab/audit_tasks/wikiaudit/source_tiers/slices.csv`,
   2026-12-09. slices.csv holds the 107 D:/4DLab outside documents of LOCAL_SOURCES.csv once each (27/27/27/26).
2. `tiers.py build T-AUD-292` prints `wrote TIERS_T-AUD-292.csv: 26 documents`; a bare frame fails check (exit 1); a
   frame filled with a real line of each document passes (exit 0); a wrong quote fails (exit 1). Cowork, 2026-12-09.
3. Tier definitions: `C:/4DApp/external_research/HARMONIZATION_PLAN_20261209.md` "Source tiers".

### Rulings and the tradeoff that lost ###
- Four slices of 26-27 documents, most-cited first (strict split). Lost: one row of 107 documents.
- A verbatim evidence line per tier, checked by script. Lost: a free-text reason only (unverifiable).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | filled sample: `OK T-AUD-292: 26 documents, A=0 B=0 C=0 D=26 X=0`, exit 0; bare frame exit 1 |
| step 2 | DEFERRED | lists only the three created paths |

### Exclusivity ###
Each row writes its own TIERS file; rows T-AUD-289..292 run one after another on the lane, each on `audit-<ID>`
stacked on the previous row's branch, the first on `audit-T-AUD-288`.

### Progress hook ###
T-AUD-292: source tiers for 26 D:/4DLab documents (slice 4/4); `tiers.py check` OK.

### Cold read ###
cold read 2026-12-09: arm reader (DELTA, patched task): 0 findings, `recheck/scratch/coldread_T-AUD-292.md`. Its note on `_INDEX.md` (X or D) is settled by the X rule (project-generated index; slices 290-291 ruled them X).

### Correction history ###
- 2026-12-09 (before dispatch): R2 gained the plain-list line. In T-AUD-291 the implementer ruled 14 DTC code lists
  (L0072-L0085) X for their title line; Cowork ruled them D (scraped lists with OCR artefacts, no AI sign). Slice
  T-AUD-292 holds 23 more DTC lists (L0086-L0108).
