# T-AUD-42 — VINLab code claim register slice 1 (`cylinder_heuristic.py`)

## Readiness challenge
- (a) Starting state matches task: branch is `agy/T-AUD-42` (expected per `T-AUD-42.go.txt`), `git status --porcelain` is empty, `claims_vinlab.csv` has only the header line, and all 9 precondition files exist (`checked`).
- (b) Test fails for intended reason: `check_code_claims.py --group vinlab --files 'labs/vinlab/vinlab/overlay/cylinder_heuristic.py'` prints `CLAIMS FAIL 60 error(s)` because `claims_vinlab.csv` has 0 rows for the 60 non-auto candidates in `cylinder_heuristic.py`.
- (c) Independently derived decisive expected value compared with test: `candidates_vinlab.csv` has 60 non-auto candidates in `labs/vinlab/vinlab/overlay/cylinder_heuristic.py`, matching P3 (`CLAIMS FAIL 60 error(s)`) before edits and P2 (`CLAIMS OK group=vinlab scope=labs/vinlab/vinlab/overlay/cylinder_heuristic.py candidates 60 covered claims <N>`) after classification.
- (d) No contradiction or missing decision prevents implementation: `codeaudit/README.md`, `wikiaudit/README.md`, `T-AUD-42` rulings R1-R7, and `T-AUD-42.go.txt` define the exact schema, IDs (`VK0001`..), classes, and scope.
- (e) Teach-back: Classify all 60 non-auto candidates in `labs/vinlab/vinlab/overlay/cylinder_heuristic.py` into `apps/wired/audit_tasks/codeaudit/claims_vinlab.csv` with citations checked against local docs and `same_as` linked to GASLab wiki or earlier `VK` claims where matching. The decisive check is `check_code_claims.py --group vinlab --files 'labs/vinlab/vinlab/overlay/cylinder_heuristic.py'` printing P2 (`CLAIMS OK ... candidates 60 covered ...`) with no `ERROR`, zero out-of-slice rows, and zero removed lines in `claims_vinlab.csv`.

## Assumptions worked past
- `T-VL-7 task spec` is cited in `cylinder_heuristic.py` (`T-VL-7 task spec displacement band table`, `T-VL-7 task spec`), but no `T-VL-7` task spec file exists in the clone; `labs/vinlab/wiki/11_engine_resolution.md` §11.5 and `labs/vinlab/wiki/12_brand_cylinder_rules.md` mirror the shipped values, and the 14 claims whose only citation is `T-VL-7` are counted as "citation not found" per R4.
- `labs/vinlab/decypher.md` is the `docs/decypher.md` / `decypher.md` referenced by `cylinder_heuristic.py` (resolved by file name in `labs/vinlab/` per R4).

## Register summary (Success criterion 3)
- `classes`: `NON_DOMAIN=1 RULE_OF_THUMB=59`
- `suspect`: `2`
- `same_as_wiki`: `0`
- Empty `citation`: `0`
- Citation not found: `14` (claims citing only `T-VL-7 task spec` / `T-VL-7 task spec displacement band table`: `VK0001`–`VK0009`, `VK0029`–`VK0031`, `VK0055`–`VK0056`; no `T-VL-7` file exists in the clone)
- Suspect claims:
  1. `VK0024` (`K0080`, `labs/vinlab/vinlab/overlay/cylinder_heuristic.py:139`): `BMW numeric-code I6 cylinder count = 6` — `decypher.md §BMW Simplified BMW rule checks 20 vs 25/26 prefix for 2.0 < disp < 2.5 and comment L133 says >=2.5 -> I6; code returns I6 for all 2.0 < disp < 4.0`.
  2. `VK0059` (`K0124`, `labs/vinlab/vinlab/overlay/cylinder_heuristic.py:323`): `PSA legacy prefix cylinder count = 4` — `decypher.md §Peugeot / Citroen lists ES9 / ESX as 6-cyl V6 (2.9-3.0 L), not I4; regex [EX][USW] matches ES as I4`.

## VERIFICATION GATE
- Step 1 (`check_code_claims.py --group vinlab --files 'labs/vinlab/vinlab/overlay/cylinder_heuristic.py'`): PASS
  - `classes NON_DOMAIN=1 RULE_OF_THUMB=59`
  - `suspect 2 same_as_wiki 0`
  - `CLAIMS OK group=vinlab scope=labs/vinlab/vinlab/overlay/cylinder_heuristic.py candidates 60 covered claims 60`
- Step 2 (out-of-slice candidate count): `0` (PASS)
- Step 3 (removed lines in `claims_vinlab.csv` diff): `0` (PASS)

## CODE REVIEW
- All 60 non-auto candidates in `labs/vinlab/vinlab/overlay/cylinder_heuristic.py` (`K0053`..`K0125`) are covered in candidates order as `VK0001`..`VK0060`.
- Only `claims_vinlab.csv`, this note, and `RESULT_T-AUD-42.md` were written.
- `K0075` (`len(code) >= 3 and code[1].isdigit() and code[2].isdigit()`) classified as `NON_DOMAIN` per R2; all 59 heuristic displacement/cylinder-count rules classified as `RULE_OF_THUMB` per R5.
- Citations checked against `labs/vinlab/decypher.md`; both contradictions (`VK0024`, `VK0059`) flagged in `suspect`.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| impl | 2026-12-07T18:39:05Z | 2026-12-07T18:40:25Z | 1.34 | ABSENT |
