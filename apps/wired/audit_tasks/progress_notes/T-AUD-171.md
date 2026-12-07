# Progress Note: T-AUD-171

## Readiness challenge
- (a) Starting state matches task: `git status --porcelain` is empty, `labs/comlab/comlab/config/global_fault_registry.json` is present, preconditions `checked`, step 1 prints `LEFT 14` (P1), and step 2 prints `460 passed`, `193 passed`, `79 passed` (P2 before). Branch is `agy/T-AUD-171` (expected per lane rule in `T-AUD-171.go.txt`).
- (b) Test/check fails for intended reason: `file_check.py` currently fails to reach `LEFT 0` (`LEFT 14`) because `global_fault_registry.json` and 13 test reads of it are still present.
- (c) Independently derived decisive expected value compared with test: deleting the 1 file and updating/deleting the 13 code reads in R2-R3 removes all 14 hits reported by `file_check.py`, yielding `LEFT 0`; R2 deletes 4 tests (2 in `TestModernFamiliesAbsentInScope`, 1 in `TestChemicalSignatureGuard`, 1 in `test_t_aud_116_dead_cat_o2_gate.py`) and R3 drops 2 parametrized cases in `test_t_coma_31_config_text_encoding.py` (`FILES` shrinks from 15 to 14, 2 parametrized tests each drop 1 case), so comlab drops by 6 (`460 -> 454`).
- (d) No contradiction or missing decision prevents implementation: R1-R3 name every file, line, and exact edit; lane rules resolve the worktree branch name, `rm` vs `git rm`, no-commit rule, and editable-install behavior for steps 2 and 4.
- (e) Teach-back: Delete `labs/comlab/comlab/config/global_fault_registry.json` and remove or trim every test read of it per R1-R3 so no COMLab or wired test references the retired v1 registry file. The decisive checks in this worktree are Verification step 1 (`file_check.py` printing `LEFT 0`) and step 3 (`ruff check` printing `All checks passed!`), while steps 2 and 4 are run before and after to record baseline/unchanged editable-install counts for Cowork's post-promote verification.

## Assumptions worked past
- Worktree lane rules (`T-AUD-171.go.txt`) override the task header's `fix/T-AUD-171` branch check, `git commit` deliverable, and `git branch`/`git log` paste in RESULT.
- In `apps/wired/tests/test_t_aud_61_o2_voltage_thresholds.py`, R3 states "in its docstring, `the ERR-SF-002 user texts` becomes `the KG SF-002 text`" while the actual docstring says `the ERR-SF-002 user texts and the SF-003 description state the same 0.85 V as the gate.`; replacing the substring `the ERR-SF-002 user texts` with `the KG SF-002 text` preserves the rest of the sentence cleanly.

## VERIFICATION GATE
- Step 1 (before): `LEFT 14` (`C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/T-AUD-171/file_check.py`)
- Step 1 (after): `LEFT 0` (exit 0)
- Step 2 (before): comlab `460 passed in 10.50s`; wired `193 passed in 11.25s`; ui `79 passed in 7.86s`
- Step 2 (after): comlab `454 passed in 10.63s`; wired `193 passed in 10.72s`; ui `79 passed in 7.01s`
- Step 3 (after): `All checks passed!` (`C:/4DApp/.venv-loop/Scripts/ruff.exe check --no-cache ...`, exit 0)
- Step 4 (after): `changed 0 of 314`, `family accuracy 223 of 314 (before 223)`, `gained 0 lost 0` (`verdicts.py` -> `C:/4DApp/recheck/T-AUD-171/after.json`, `corpus_delta.py`, exit 0; note editable installs in worktree resolve Python imports to `C:\4DApp\repo`, so Cowork re-runs steps 2 and 4 after promote)
- Verdict: CLEAN

## CODE REVIEW
1. Scope (BLOCKING): PASS. Every edited file and deleted file matches `### Files to touch ###` and R1-R3. No drive-by refactors or out-of-scope edits.
2. Contracts (BLOCKING): PASS. No new fields added; retired v1 registry test reads removed cleanly while KG and v2 rule checks remain intact.
3. Provenance (BLOCKING): PASS. Updated count in `test_t_coma_31_config_text_encoding.py` carries `# the 14 KG files (T-COMA-31 review L3; registry file deleted in T-AUD-171)`.
4. Boundaries (BLOCKING): PASS. No cross-lab imports introduced.
5. Tests: PASS. Comlab `454 passed`, wired `193 passed`, ui `79 passed`, `ruff check` `All checks passed!`.
6. Structural craft (WARNING): None.

## Time
phase | start | end | minutes | context at end
impl | 2026-12-07T08:59:14Z | 2026-12-07T09:02:17Z | 3.05 | ABSENT
