# T-AUD-308 — authoring sidecar (Windows Cowork, 2026-12-09)

Input: T-AUD-306 (accepted inline): `ruling.py sourcemap` wrote `source_map.csv`, 36 documents (S054-S089) that the
158 non-OPEN verdicts of T-AUD-297..305 rest on. Split strictly: rows 1-18 here, 19-36 in T-AUD-309. Tier 2.

### Verified context ###
1. `ruling.py mapcheck 1 18 | grep -c '^FAIL row'` -> `18` (bare frame), 2026-12-09.
2. Rows 1-18: L0023 D, L0025 C, L0026 C, L0028 C, L0053 C, L0113 C, L0121 C, L0122 C, L0130 C, L0131 C, L0133 C,
   L0134 C, L0147 C, L0148 C, L0158 D, L0519 B NON-PETROL, L0526 B, L0536 C (`awk` over source_map.csv).
3. `mapcheck` mutant: a changed tier in row 21 -> `FAIL row 21 L0565: frame column changed`; rows 1-18 filled with
   placeholder values -> no FAIL for them (Cowork, 2026-12-09).
4. 11 of the 36 paths are PDFs; their text is in `C:/4DApp/recheck/scratch/locallit/text/<sha8>.txt` (188 files).

### Rulings and the tradeoff that lost ###
- Kind ties go to the weaker kind (R4 order). Lost: the stronger kind (would let a weak source confirm a LEGAL_LIMIT).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | rows 1-18 filled with placeholders: no `FAIL row 1..18` line; exit 0 when no other row is checked |
| step 2 | DEFERRED | lists only source_map.csv, the note and the RESULT |

### Exclusivity ###
T-AUD-309 edits rows 19-36 of the same file; it runs after this row, on `audit-T-AUD-309` stacked on this branch.

### Progress hook ###
T-AUD-308: source map rows 1-18 (S054-S071) filled; `ruling.py mapcheck 1 18` OK.

### Cold read ###
skipped, plan-gated (no trigger: new file, no contradiction grep hit).

### Correction history ###
