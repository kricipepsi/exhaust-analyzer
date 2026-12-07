# Result

## Status
completed

## Summary
Added an early `code.startswith("ES")` return in `_infer_psa` (`labs/vinlab/vinlab/overlay/cylinder_heuristic.py`) so PSA ES9/ESX 3.0 L V6 engine codes resolve to `CylinderHint(6, "V6", "NATURALLY_ASPIRATED", "brand_rule")` instead of matching the `^([EX][USW])` and `^([EP])([FWS])` I4 patterns. Updated `test_psa_es_family` and added `test_psa_esx_v6`, `test_psa_ew_still_i4`, and `test_psa_ep_still_i4` in `labs/vinlab/tests/unit/test_cylinder_heuristic.py`, confirming the R3 red gate on unmodified code and full green verification afterward.

## Files changed
- `labs/vinlab/vinlab/overlay/cylinder_heuristic.py` (MODIFIED)
- `labs/vinlab/tests/unit/test_cylinder_heuristic.py` (MODIFIED)
- `apps/wired/audit_tasks/progress_notes/T-AUD-213.md` (CREATED)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-213.md` (CREATED)

## Commands executed
1. First action & clock: `git branch --show-current; git status --porcelain; (Select-String -Pattern 'XU/ES/EW prefix' -Path 'labs/vinlab/vinlab/overlay/cylinder_heuristic.py').Count; (Get-Date).ToUniversalTime().ToString('yyyy-MM-ddTHH:mm:ssZ')`
2. Preconditions: `Test-Path` on `cylinder_heuristic.py`, `test_cylinder_heuristic.py`, `decypher.md`
3. R3 red gate (after R2, before R1): `C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q tests/unit/test_cylinder_heuristic.py` (from `labs/vinlab`)
4. Verification steps 1–3 & status:
   - `C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q tests` (from `labs/vinlab`)
   - `C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q tests` (from `labs/dnalab`)
   - `C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q apps/wired/tests`
   - `C:/4DApp/.venv-loop/Scripts/ruff.exe check --no-cache labs/vinlab/vinlab/overlay/cylinder_heuristic.py labs/vinlab/tests/unit/test_cylinder_heuristic.py`
   - `git status --porcelain`

## Validation evidence
- R3 red gate (before R1): `2 failed, 46 passed in 0.52s` (`test_psa_es_family` and `test_psa_esx_v6` both failed with `AssertionError: assert 4 == 6`).
- Step 1 (VINLab): `407 passed, 8 skipped in 9.56s`.
- Step 2 (DNALab & wired): `27 passed in 0.47s` (DNALab), `195 passed in 10.34s` (wired).
- Step 3 (ruff): `All checks passed!`.

## Criteria
- 1 (Step 1 VINLab `407 passed, 8 skipped`, 0 failed): MET — `407 passed, 8 skipped in 9.56s`.
- 2 (Step 2 DNALab and wired as P2): MET — `27 passed in 0.47s` and `195 passed in 10.34s`.
- 3 (Step 3 `All checks passed!`): MET — `All checks passed!`.
- 4 (Note records R3 failure output and step 1–3 lines): MET — recorded in `apps/wired/audit_tasks/progress_notes/T-AUD-213.md`.

## Decisions the task did not specify
- Adapted bash verification commands to Windows PowerShell 5.1 syntax and worktree branch `agy/T-AUD-213` per `T-AUD-213.go.txt` lane rules.

## Pre-existing changes preserved
none (working tree was clean at start)

## Rollback
`git restore labs/vinlab/vinlab/overlay/cylinder_heuristic.py labs/vinlab/tests/unit/test_cylinder_heuristic.py` and remove the untracked note and result files.

## Remaining risks or uncertainties
- `labs/vinlab/wiki/12_brand_cylinder_rules.md:208` still describes the old rule (explicitly out of scope for T-AUD-213).
