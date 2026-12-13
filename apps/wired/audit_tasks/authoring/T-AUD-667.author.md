# T-AUD-667 — authoring sidecar (Windows Cowork, 2026-12-13)

Operator 2026-12-13: "register task to recheck findings so that we establish baseline". 193 findings in 8 slices of
19-27 (strict split); template for all 8: `C:/4DApp/recheck/scratch/preauthor_20261213/gen_findings_tasks.py`.
Tier 2 (bounded checks against a fixed list), Plan NONE, Hydrogen lane (agyloop running, PID 5560).

### Verified context ###
1. Slice D3_R0 has 27 findings (`check_slice.py` `SLICES`, counted by import: C1 22, C2_C4 25, C3 19, C5_C6 27, D1 19,
   D2 27, D3_R0 27, P1-P5 27; total 193 = every `^| ID | SEV |` row of FINDINGS.md).
2. `check_slice.py` red/green: one-row C3 csv -> `ERROR F-C3-2: no row` ...; full C3 csv -> `OK slice C3: 19 findings;`.
3. FINDINGS.md has 20 `PENDING RE-CHECK` rows (never run) and 173 `UPHELD`.

### Rulings and the tradeoff that lost ###
- Re-run every finding, also UPHELD ones with a done owner row. Lost: trust the owner row's acceptance (no baseline of today's tree).
- R0 and R1-L1 join the D3 slice (governance). Lost: a ninth slice of 7.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | base: `ERROR findings_D3_R0.csv missing` (the pre-state fails) |
| step 1 | SIMULATED | C3: a complete fixture csv -> `OK slice C3: 19 findings; STILL_PRESENT 19` (same checker for every slice) |
| step 2 | DEFERRED | only this row's files |

### Exclusivity ###
Writes only `audit/recheck_20261213/findings_D3_R0.csv`, `probes_D3_R0/`, its note and RESULT. Disjoint from T-AUD-661..668.

### Progress hook ###
T-AUD-667: findings recheck slice D3_R0 (27); one verdict + evidence per finding; checker OK.

### Cold read ###
arm reader: patched before first launch (Opus headless, parallel git status); one DELTA read of T-AUD-661 covers the shared template (recheck/scratch/coldread_T-AUD-661.md).

### Correction history ###
- 2026-12-13 before first launch: Hydrogen lane out of quota (RESOURCE_EXHAUSTED, resets in about 74 h; high tried too), so the row runs on Opus headless (operator 2026-12-09 "use opus, agy is out"); Verification step 2 allows the parallel slices' files; no implementer commit.
- 2026-12-13 cold read (DELTA, 1 finding upheld): First action now allows the parallel slices' files in `git status`.
