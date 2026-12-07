# Result

## Status
completed

## Summary
Classified all 61 slice-2 non-auto candidates across the 7 remaining VINLab files (`decoder.py` 17, `data/years.csv` 31, `overlay/stress_rpm.py` 8, `models.py` 2, `overlay/horizon.py` 2, `overlay/switches.py` 1, `db/tecdoc_query.py` 0) into `apps/wired/audit_tasks/codeaudit/claims_vinlab.csv` as `VK0061`–`VK0121`, verified cited in-repo documents, linked `VK0065` to `W0001`, flagged `VK0090` (`K0137`) as `suspect`, and passed `check_code_claims.py --group vinlab` (121/121 candidates covered).

## Files changed
- `apps/wired/audit_tasks/codeaudit/claims_vinlab.csv` (modified: appended 61 claim rows `VK0061`–`VK0121`)
- `apps/wired/audit_tasks/progress_notes/T-AUD-210.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-210.md` (created)

## Commands executed
- Baseline & preconditions: `git branch --show-current`, `git status --porcelain`, `check_code_claims.py --group vinlab`, precondition file existence checks.
- Inspected uncovered candidates, source files, cited documents (`04_horizon_eras.md`, `10_decode_scope_rules.md`, `T-VINA-11c_weak_share_floor(3).md`, `ingestion.py`, `OBD_VOCABULARY.md`, `VINlookup.md`), and GASLab `wikiaudit/claims.csv`.
- Appended 61 rows (`VK0061`–`VK0121`) to `apps/wired/audit_tasks/codeaudit/claims_vinlab.csv`.
- Verification step 1: `C:/4DApp/.venv/Scripts/python.exe -I apps/wired/audit_tasks/codeaudit/check_code_claims.py --group vinlab`
- Verification step 2: out-of-group candidate check on `claims_vinlab.csv`
- Verification step 3: `git diff -- apps/wired/audit_tasks/codeaudit/claims_vinlab.csv` removed-line count and `git status --porcelain`

## Validation evidence
- Step 1:
  ```
  classes INTERNAL_PARAMETER=10 LEGAL_LIMIT=45 NON_DOMAIN=3 PHYSICAL_CONSTANT=1 RULE_OF_THUMB=62
  suspect 3 same_as_wiki 1
  CLAIMS OK group=vinlab candidates 121 covered claims 121
  ```
- Step 2: `0`
- Step 3: `0` removed lines; `git status --porcelain` lists only `claims_vinlab.csv` modified and `T-AUD-210.md` (plus `RESULT_T-AUD-210.md`) untracked.

## Criteria
| Criterion | Status | Evidence |
|---|---|---|
| 1. Step 1 prints P2 and no `ERROR` line | MET | `CLAIMS OK group=vinlab candidates 121 covered claims 121` |
| 2. Step 2 prints `0` (no out-of-group rows) | MET | `0` |
| 3. Note discloses `classes`, `suspect`, `same_as_wiki`, empty `citation` (`37`), "citation not found" (`17` slice 2 / `31` total), and lists every `suspect` claim with reason | MET | Recorded in `apps/wired/audit_tasks/progress_notes/T-AUD-210.md` (`VK0090`, plus slice-1 `VK0024`, `VK0059`) |
| 4. Only `claims_vinlab.csv` changes, by appended rows (step 3: `0` removed lines) | MET | `0` removed lines in `git diff` |

## Decisions the task did not specify
- Counted `NHTSA 49 CFR Part 565`, `OBD-II mandate`, `ENG-1`, `IDLE_RPM_SOLUTION.md`, and `UNECE R51 03 Annex 3 3.2.5.3.2.1` as "citation not found" (`17` slice-2 rows) because no corresponding document exists in the clone.
- Resolved `T-VINA-11c` to `labs/vinlab/tasks/T-VINA-11c_weak_share_floor(3).md` and `OBD_VOCABULARY.md §4.3` across all three in-repo copies (`obdlab`, `comlab`, `semantic`).
- Classified `0.0` defaults (`K0011`, `K0047`) as `NON_DOMAIN` per R2, and linked duplicate internal constants (`K0021`->`VK0069`, `K0022`->`VK0070`, `K0040`->`VK0076`, `K0130`->`VK0079`) via `same_as`.

## Pre-existing changes preserved
- `VK0001`–`VK0060` from slice 1 (`T-AUD-42`) in `claims_vinlab.csv` preserved intact (`0` removed lines).

## Rollback
- `git restore apps/wired/audit_tasks/codeaudit/claims_vinlab.csv` and remove `apps/wired/audit_tasks/progress_notes/T-AUD-210.md` and `apps/wired/audit_tasks/results/RESULT_T-AUD-210.md`.

## Remaining risks or uncertainties
- `17` slice-2 claims cite external standards/docs (`49 CFR 565`, `OBD-II mandate`, `ENG-1`, `IDLE_RPM_SOLUTION.md`, `UNECE R51 03`) not present in the clone; `49 CFR 565` and `UNECE R51 03` values were verified against domain knowledge, and the VINLab wiki cross-check follows in `T-AUD-44`.
