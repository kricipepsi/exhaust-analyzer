# T-AUD-952 — viability S15 (27 candidate cases, GAS-GIV-001 .. NS-C03)

Task: `repo/apps/wired/audit_tasks/T-AUD-952_viability_s15_952(2).md` (plan: NONE).

## Baseline

- `git status --porcelain`: `?? apps/wired/audit_tasks/progress_notes/T-AUD-951.md`,
  `?? apps/wired/audit_tasks/testcsv_v7/slices/S14.csv` (parallel row S14, T-AUD-951; left alone). Branch
  `audit-T-AUD-fixes-20261211`. BASE = `9d4b89cf`.
- Preconditions: `checked`, no `MISSING`, no `EXISTS`.
- Verification at base: step 1 prints `candidate slice: check_case runs on S15.csv in step 3`; step 2 prints
  `S15.md missing` (exit 1); step 3 has no `S15.csv`.

## Readiness

- (a) Starting state matches: only parallel-slice files untracked, branch `audit-T-AUD-fixes-20261211`, BASE `9d4b89cf`.
- (b) Step 2 fails for the intended reason: `S15.md missing`.
- (c) Independently derived decisive value: 27 R1 ids (P1 line, `SPEC.md:434`), so step 2 must print
  `verdicts 27/27 missing 0 dup 0 extra 0`; my verdicts give 0 VIABLE and 0 FIX, so `S15.csv` holds the header only
  and step 3 prints no row (`csv bad 0`, `grep -c` 0, `exit 0`).
- (d) No contradiction or missing decision blocks the work. SPEC (g) R-IDLE, R-STATE, R-OBD-PARTIAL and R-WIKI read
  before the first case.
- (e) Teach-back: write `S15.md` with one verdict line per R1 id (VIABLE, FIX or DROP, with source, trust, rulings and
  a cited reason), and `S15.csv` with the v7 row of each VIABLE or FIX case, from the documents and rulings only. The
  decisive check is `check_slice.py 15` printing `verdicts 27/27 missing 0 dup 0 extra 0` and `csv bad 0`.

## Assumptions worked past

- A1. Scratch draft. The document values of the 27 cases are in `C:/4DApp/recheck/T-AUD-952/draft.csv` (script
  `draft.py` beside it). `check_case.py` and `gen_case_table.py` ran on it; the check values in `S15.md` come from
  that run. The NS rows hold only `dtcs` (first code of the card), `primary_symptom=non_starter`, `fuel_type=petrol`
  and family `non_starter`; the Vol8 rows hold no number.
- A2. `rulings` of each verdict line = the `gen_case_table.py` triggers on the draft row (S13 pattern).
- A3. Vol7 works-cited item 9 is `gaslab_suite_with_dna.csv`, our own suite (as S14 A2). The GIV idle values cite only
  [9] (`Vol7.md:37`): circular.
- A4. A Vol7 `G_LAMBDA=FAIL` that the document does not explain is a DROP reason (S14 pattern: GAS-IMIS-001,
  GAS-POA-001). Vol7 says its λ is the Brettschneider value (`Vol7.md:4`), so a stated λ that differs from
  `lambda_chem` by more than 0.05 is an internal error of the document.
- A5. GDI is carried by `induction_type=gdi` in v6 (14 rows, for example CASE-031, EXP-N013). Not needed in the end
  (no row written).
- A6. The NS cards (`NonStartCases.md`) give no gas value, no live OBD value and no VIN: reason N and K of S13.
  The six primary article folders of SPEC (f) have no NS DTC (`grep -rli` for each code: 0 files, except P0200 in
  `misfires/misfire-diagnosis.md:98`, a misfire article, not a no-start case), so no primary second source exists.

## Work

- GAS-GIV-001 (`Vol7.md:598-621`): `G_LAMBDA=FAIL (lambda_chem=1.186; lambda_analyser=1.238; diff=0.052)`; idle O₂ 4.00
  and λ 1.238 (lean) are the opposite direction of the wiki (`06a:44` O₂ below 0.5 %, λ below 1.0; ontology
  `gas_lab_ontology.yaml:336,338` o2 0-0.5, lambda 0.85-1.0): `wiki-dispute`. DROP.
- GAS-HPF-001 (`Vol7.md:622-645`): gases inside FAULT_GDI_HPFP_INTERNAL_SEAL_LEAK (`06a:54`), but
  `G_LAMBDA=FAIL (lambda_chem=0.855; lambda_analyser=0.794; diff=0.061)`. The formula value 0.855 lies outside the
  wiki band λ < 0.85 (`06a:54`; ontology `:374` lambda 0.5-0.85), so no correction fits both the formula and the
  wiki. DROP.
- VOL8-1, VOL8-4 (`Vol8.md:165-168`, `:177-180`): prose proposals, no number; VOL8-1 symptom is cold-start stalling.
  DROP.
- NS-A01 .. NS-C03 (`NonStartCases.md:13-155`): N, K, own-wiki-derived with no primary second source; NS-C01..C03
  `basic`. DROP.

## VERIFICATION GATE

Run from `C:/4DApp/repo` after commit `3a1a2265`:
- Step 1: `candidate slice: check_case runs on S15.csv in step 3` (expected, base and after).
- Step 2: `verdicts 27/27 missing 0 dup 0 extra 0` and `csv bad 0`, exit 0. The base failure `S15.md missing` is gone.
- Step 3: `0` then `exit 0`. `S15.csv` holds the header only (75 columns: 69 v6 + 6 SPEC (a)); no VIABLE or FIX case.
- Step 4: no line for `S15.md` or `S15.csv` after commit 1. Lines present for parallel rows: `progress_notes/T-AUD-953.md`,
  `slices/S16.csv`, `slices/S16.md` (left alone); this note and the RESULT until commit 2.

## CODE REVIEW

- No code changed. Deliverables are one Markdown verdict file and one header-only CSV.
- Every R1 id has one line, in R1 order (check_slice). Every DROP reason cites a check with its values, a `file:line`
  or a ruling. Two line refs (NS:64, NS:70) were wrong on the first draft and corrected to NS:65, NS:71 by `sed -n`.
- No engine run; the only computation is `check_case.py` and `gen_case_table.py` on the scratch draft.
- Commit 1 touches only `slices/S15.md` and `slices/S15.csv` (`git show --stat HEAD`).

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to commit 1 | 2026-12-15T14:41:36Z | 2026-12-15T14:46:31Z | 4 | ABSENT |
