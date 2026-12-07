# Result

## Status
completed

## Summary
Appended 120 claim rows (`VD0282`–`VD0401`) to `apps/wired/audit_tasks/labaudit/vinlab_docs_claims.csv` covering all 97 non-auto candidates in slice 3 (`C0290`–`C0419`, `docs/DLD_VINLab.md` and `docs/BDD_VINLab.md`), linked domain claims to root wiki/earlier-VD claims per R1–R5, and flagged 1 suspect (`VD0380` on `12-14` vs `VD0016` `12–13`).

## Files changed
- `apps/wired/audit_tasks/labaudit/vinlab_docs_claims.csv` (appended `VD0282`–`VD0401`)
- `apps/wired/audit_tasks/progress_notes/T-AUD-207.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-207.md` (created)

## Commands executed
- `C:/4DApp/.venv/Scripts/python.exe -I apps/wired/audit_tasks/labaudit/register.py check --lab vinlab --set docs --first C0001 --last C0289`
- `C:/4DApp/.venv/Scripts/python.exe -I apps/wired/audit_tasks/labaudit/register.py check --lab vinlab --set docs --first C0290 --last C0419`
- `C:/4DApp/.venv/Scripts/python.exe -I -c "import csv; print(sum(1 for r in csv.DictReader(open('apps/wired/audit_tasks/labaudit/vinlab_docs_claims.csv', encoding='utf-8')) if not 'C0001' <= r['cand_id'] <= 'C0419'))"`
- `git diff --name-only -- apps/wired/audit_tasks/labaudit/vinlab_docs_candidates.csv labs/vinlab/docs`
- `git status --porcelain`

## Validation evidence
- Step 1:
  - `classes INTERNAL_PARAMETER=177 LEGAL_LIMIT=83 NON_DOMAIN=138 PHYSICAL_CONSTANT=2 TYPICAL_RANGE=1`
  - `suspect 4`
  - `CLAIMS OK vinlab/docs range C0290-C0419 candidates 97 covered claims 401`
- Step 2: `0 0`

## Criteria
- 1: MET — Step 1 prints `classes ...`, `suspect 4`, and `CLAIMS OK vinlab/docs range C0290-C0419 candidates 97 covered claims 401` (exit 0).
- 2: MET — Step 2 prints `0` out-of-range claims and `0` changed candidate/doc files; `git status --porcelain` lists only the three deliverable files.
- 3: MET — `apps/wired/audit_tasks/progress_notes/T-AUD-207.md` discloses the Step 1 lines, link counts, and suspect table.

## Decisions the task did not specify
- `C0300` / `C0306` (`9` StrEnums in `models.py`) classified as `INTERNAL_PARAMETER` (`VinDNA enum count`), with `C0306` linked to `VD0285`.
- `C0310` (`EURO_1 … EURO_7 (7)`) recorded as two claims: `1–7` (`Euro emission class range`, linked to `VD0206`) and `7` (`EuroEmissionCategory member count`, unlinked).
- `C0366` (`Honda | J-series ≥ 3.0 L → V6; D/B/F/K/R/J/L → I4`) recorded as `>= 3.0` L (`same_as=VW0197`), `6` cylinders (unlinked), and `4` cylinders (unlinked), matching the `VW` register granularity.

## Pre-existing changes preserved
- None (clean worktree at start).

## Rollback
- `git restore apps/wired/audit_tasks/labaudit/vinlab_docs_claims.csv` and remove the two untracked files (`apps/wired/audit_tasks/progress_notes/T-AUD-207.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-207.md`).

## Remaining risks or uncertainties
- None.
