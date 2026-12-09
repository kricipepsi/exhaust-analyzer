# T-AUD-309 — authoring sidecar (Windows Cowork, 2026-12-09)

Input: T-AUD-306 (accepted inline): `ruling.py sourcemap` wrote `source_map.csv`, 36 documents (S054-S089) that the
158 non-OPEN verdicts of T-AUD-297..305 rest on. Split strictly: rows 1-18 in T-AUD-308, 19-36 here. Tier 2.

### Verified context ###
1. `ruling.py mapcheck 19 36 | grep -c '^FAIL row'` -> `18` (bare frame), 2026-12-09.
2. Rows 19-36: L0548 B NP, L0564 B, L0565 B NP, L0579 B, L0582 B NP, L0646 B, L0665 B NP, L0668 B, L0681 B, L0688 C,
   L0697 C, L0715 B, L0717 B, L0720 B NP, L0760 B NP, L0768 B, L0804 B, L0808 B NP (NP = NON-PETROL; `awk` over
   source_map.csv).
3. `mapcheck` mutant: see T-AUD-308 sidecar item 3 (same tool).

### Rulings and the tradeoff that lost ###
- Kind ties go to the weaker kind (R4 order). Lost: the stronger kind.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | rows filled with placeholders: no `FAIL row` line for them (T-AUD-308 rehearsal, same tool) |
| step 2 | DEFERRED | lists only source_map.csv, the note and the RESULT |

### Exclusivity ###
Runs after T-AUD-308 on `audit-T-AUD-309` stacked on `audit-T-AUD-308`; edits only rows 19-36.

### Progress hook ###
T-AUD-309: source map rows 19-36 (S072-S089) filled; `ruling.py mapcheck 19 36` OK.

### Cold read ###
skipped, plan-gated (no trigger: new file, no contradiction grep hit).

### Correction history ###
