# T-AUD-210 — VINLab code claim register slice 2 (decoder, years.csv, overlays)

## Readiness challenge
- (a) Starting state matches task: branch is `agy/T-AUD-210` (expected per `T-AUD-210.go.txt`), `git status --porcelain` is empty, `claims_vinlab.csv` has header + 60 slice-1 rows (`VK0001`–`VK0060`), and all 9 precondition files exist (`checked`).
- (b) Test fails for intended reason: `check_code_claims.py --group vinlab` prints `CLAIMS FAIL 61 error(s)` because 61 non-auto candidates in slice 2 (`decoder.py` 17, `data/years.csv` 31, `overlay/stress_rpm.py` 8, `models.py` 2, `overlay/horizon.py` 2, `overlay/switches.py` 1, `db/tecdoc_query.py` 0) are uncovered.
- (c) Independently derived decisive expected value compared with test: `candidates_vinlab.csv` has 168 total candidates (47 auto, 121 non-auto), with 60 covered by `VK0001`–`VK0060` and 61 uncovered, matching P3 (`CLAIMS FAIL 61 error(s)`) before edits and P2 (`CLAIMS OK group=vinlab candidates 121 covered claims <N>`) after classification.
- (d) No contradiction or missing decision prevents implementation: `codeaudit/README.md`, `wikiaudit/README.md`, `T-AUD-210` rulings R1-R7, and `T-AUD-210.go.txt` define the exact schema, IDs (`VK0061`..), classes, and scope.
- (e) Teach-back: Classify all 61 remaining non-auto candidates across the 7 slice-2 VINLab files into `apps/wired/audit_tasks/codeaudit/claims_vinlab.csv` starting at `VK0061`, checking citations against local docs and linking `same_as` to GASLab wiki or earlier `VK` claims where matching. The decisive check is `check_code_claims.py --group vinlab` printing P2 (`CLAIMS OK group=vinlab candidates 121 covered claims <N>`) with no `ERROR`, zero out-of-group candidate rows, and zero removed lines in `claims_vinlab.csv`.

## Assumptions worked past
- `NHTSA 49 CFR Part 565`, `OBD-II mandate`, `ENG-1 majority-share distribution (median ~0.71)`, `IDLE_RPM_SOLUTION.md`, and `UNECE R51 03 Annex 3 3.2.5.3.2.1` are not present as documents in the clone; they are counted under "citation not found" per R4, while their values were still checked against domain knowledge per R6.
- `OBD_VOCABULARY.md` exists at `labs/obdlab/docs/OBD_VOCABULARY.md`, `labs/comlab/docs/Vocabulary/OBD_VOCABULARY.md`, and `labs/semantic/vocabul/OBD_VOCABULARY.md`; §4.3 was checked in all three copies.
- `T-VINA-11c` resolves to `labs/vinlab/tasks/T-VINA-11c_weak_share_floor(3).md` (P4: `_WEAK_SHARE_FLOOR = 0.50`).

## Register summary (Success criterion 3)
- `classes` (full `claims_vinlab.csv`, 121 claims): `INTERNAL_PARAMETER=10 LEGAL_LIMIT=45 NON_DOMAIN=3 PHYSICAL_CONSTANT=1 RULE_OF_THUMB=62`
- `suspect`: `3` total (`1` in slice 2, `2` in slice 1)
- `same_as_wiki`: `1` (`VK0065` -> `W0001`)
- Empty `citation`: `37` in slice 2 (`37` total in `claims_vinlab.csv`: 6 in `decoder.py`/`models.py` + 31 in `data/years.csv`)
- Citation not found: `17` in slice 2 (`VK0061`–`VK0064`, `VK0070`, `VK0072`, `VK0074`–`VK0077`, `VK0079`, `VK0084`–`VK0089`), plus `14` from slice 1 = `31` total
- Suspect claims:
  1. `VK0090` (`K0137`, `labs/vinlab/vinlab/overlay/switches.py:27`, slice 2): `wideband upstream O2 sensor model-year threshold = >= 2001` — `OBD_VOCABULARY.md §4.3 only defines O2SensorType enum values and does not state a 2001 wideband transition; labs/comlab/wiki/04_horizon_eras.md §HORIZON_ADAPTIVE puts narrowband upstream O2 as primary feedback for ~2001-2011 (Euro 3-4) and wideband O2 at Euro 5-6 (~2011+)`.
  2. `VK0024` (`K0080`, `labs/vinlab/vinlab/overlay/cylinder_heuristic.py:139`, slice 1): `BMW numeric-code I6 cylinder count = 6` — `decypher.md §BMW Simplified BMW rule checks 20 vs 25/26 prefix for 2.0 < disp < 2.5 and comment L133 says >=2.5 -> I6; code returns I6 for all 2.0 < disp < 4.0`.
  3. `VK0059` (`K0124`, `labs/vinlab/vinlab/overlay/cylinder_heuristic.py:323`, slice 1): `PSA legacy prefix cylinder count = 4` — `decypher.md §Peugeot / Citroen lists ES9 / ESX as 6-cyl V6 (2.9-3.0 L), not I4; regex [EX][USW] matches ES as I4`.

## VERIFICATION GATE
- Step 1 (`C:/4DApp/.venv/Scripts/python.exe -I apps/wired/audit_tasks/codeaudit/check_code_claims.py --group vinlab`): PASS
  - `classes INTERNAL_PARAMETER=10 LEGAL_LIMIT=45 NON_DOMAIN=3 PHYSICAL_CONSTANT=1 RULE_OF_THUMB=62`
  - `suspect 3 same_as_wiki 1`
  - `CLAIMS OK group=vinlab candidates 121 covered claims 121`
- Step 2 (out-of-group candidate count): `0` (PASS)
- Step 3 (removed lines in `claims_vinlab.csv` diff): `0` (PASS); `git status --porcelain` lists only `claims_vinlab.csv` modified and `T-AUD-210.md` (plus `RESULT_T-AUD-210.md`) untracked.

## CODE REVIEW
- All 61 slice-2 non-auto candidates (`decoder.py` 17, `models.py` 2, `overlay/horizon.py` 2, `overlay/stress_rpm.py` 8, `overlay/switches.py` 1, `data/years.csv` 31, `db/tecdoc_query.py` 0) are appended in candidates order as `VK0061`–`VK0121`.
- Only `claims_vinlab.csv`, this note, and `RESULT_T-AUD-210.md` were written.
- `K0011` and `K0047` (`0.0` defaults) classified as `NON_DOMAIN` per R2; `years.csv` rows classified per R5 (`LEGAL_LIMIT`, `era_bucket` as condition); `K0007` linked to `W0001`; duplicate internal constants (`K0021`->`VK0069`, `K0022`->`VK0070`, `K0040`->`VK0076`, `K0130`->`VK0079`) linked via `same_as`.
- Cited in-repo documents (`labs/comlab/wiki/04_horizon_eras.md:54`, `T-VINA-11c`, `labs/vinlab/wiki/10_decode_scope_rules.md §10.8`, `labs/comlab/comlab/schemas/ingestion.py`, `OBD_VOCABULARY.md §4.3`) were opened and checked; `VK0090` (`K0137`) flagged `suspect`.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| impl | 2026-12-07T18:42:51Z | 2026-12-07T18:44:44Z | 1.88 | ABSENT |
