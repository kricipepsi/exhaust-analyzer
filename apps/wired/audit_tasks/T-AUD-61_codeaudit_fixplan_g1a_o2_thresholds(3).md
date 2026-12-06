### Routing ###
`audit`, row T-AUD-61 (fix plan `codeaudit/FIX_PLAN_MISMATCH.md`, group G1a, ruling + fix). Code row in the app clone
`C:/4DApp/repo`, on branch `fix/T-AUD-61` (built on `fix/T-AUD-60`).
- **Test length: 2/5.** Three pytest suites and one corpus run, about 1 min in total.
- **Runs real compute: NO.**
- **Expected wall-clock: 20 min.** Stop rule: at 35 min, commit what passes, write `## Time` and a partial RESULT.
- **Plan: NONE.** Cowork's ruling sets every value; Cowork rehearsed the change (`C:/4DApp/recheck/T-AUD-61/`).
- **Overnight:** no.

### Goal ###
The COMLab narrowband O2 voltage gates and texts follow the OBDLab wiki zones: SF-001 biased high `o2_voltage > 0.6`,
SF-002 biased low `o2_voltage < 0.4`, SF-003 stuck rich `o2_voltage > 0.85`, and every stuck-rich text says 0.85 V.
Done is the new test passing, the pinned suites equal to P2, and the corpus unchanged.

### Pinned values ###
| id | value | population | command |
|---|---|---|---|
| P1 | base: `test_t_aud_61_o2_voltage_thresholds.py` `4 failed`; registry `510 passed, 5 skipped`; comlab `614 passed`; wired `189 passed` | base `fix/T-AUD-60` | Cowork's rehearsal |
| P2 | after: new test file `4 passed`; registry `510 passed, 5 skipped`; comlab `614 passed`; wired `193 passed`; corpus `changed 0 of 314`, `family accuracy 224 of 314 (before 224)` | the edits below | steps 1-3 |

`$PY` is `C:/4DApp/.venv/Scripts/python.exe`. Everything in `C:/4DApp/recheck/T-AUD-61/` and
`C:/4DApp/recheck/T-COMA-6/verdicts.py` is Cowork's: read and run it, do not edit it.

### Rulings that bind ###
- **R1 (Cowork ruling, fix plan G1a).** T-AUD-60 found no page that states a trip threshold (`codeaudit/sourcing/
  G1a.csv`: 6 UNSOURCED); the sources give the 0.1-0.9 V swing, the ~0.45 V pivot and stuck at 0 or 1 V. Inside those
  bounds the wiki zones win: stoich band 0.41-0.59 V (OW0140), so biased high is `> 0.6` (OW0156) and biased low
  `< 0.4` (OW0154); stuck rich is `> 0.85` (OW0079), above the 0.8-0.9 V rich peaks of a healthy sensor. Lost: the code
  values `>= 0.55` and `<= 0.35` (they fire on normal stoich-band freeze-frame readings) and `> 0.7`/`>= 0.8` (inside
  the healthy rich peak).
- **R2** Edits, exactly these and no others (Cowork's `rehearsal.patch` is the reference):
  - `labs/comlab/registry/rules/sensor_fault.json`: SF-001 `o2_voltage` row `"ge", 0.55` → `"gt", 0.6`; SF-002 row
    `"le", 0.35` → `"lt", 0.4`; SF-003 GATING row `"ge", 0.8` → `"gt", 0.85`; SF-003 description `pegged > 0.80 V` →
    `pegged > 0.85 V`.
  - `labs/comlab/comlab/config/global_fault_registry.json`: `stuck rich > 0.7 V` → `stuck rich > 0.85 V`;
    `stuck-rich > 0.7 V` → `stuck-rich > 0.85 V`.
  - `labs/comlab/comlab/config/kg/sensor_fault.json`: `reads > 0.7 V indefinitely` → `reads > 0.85 V indefinitely`.
  - `apps/wired/tests/test_t_coma_15_o2_bias_direction.py`: the `test_voltage_rows_unchanged` parameters `ge`/`le` →
    `gt`/`lt`, and its docstring to `> 0.6` / `< 0.4` with `(T-AUD-61)`.
  - `apps/wired/tests/test_t_aud_61_o2_voltage_thresholds.py`: copy `C:/4DApp/recheck/T-AUD-61/
    test_t_aud_61_o2_voltage_thresholds.py` unchanged.
- **R3** Keep each file's line ends and JSON layout: edit the values in place, do not re-serialise the JSON.
- **R4** `labs/comlab/registry/tests/test_render_case_library.py` rewrites `labs/comlab/registry/docs/
  case_library.html`: restore it with `git checkout --` after step 1.

### First action ###
```bash
cd C:/4DApp/repo && git branch --show-current && git status --porcelain && test -f C:/4DApp/recheck/T-AUD-61/rehearsal.patch && echo rehearsal
```
```
fix/T-AUD-61
rehearsal
```
`git status --porcelain` prints nothing. Anything else is a stop.

### Success criteria ###
1. Steps 1-3 print P2.
2. Step 4 prints nothing: the tracked diff equals `rehearsal.patch`.
3. One commit on `fix/T-AUD-61` holds the six files of R2; `git status --porcelain` is empty after it.

### Context ###
- `o2_voltage` is one freeze-frame reading (`labs/comlab/comlab/core/fault_atlas_router.py:514`), so a gate inside
  the healthy switching band fires on a healthy sensor's snapshot.
- The corpus has no case that reaches these gates at the changed values (P2: 0 of 314 changed).

### Preconditions ###
```bash
cd C:/4DApp/repo && for p in C:/4DApp/recheck/T-AUD-61/rehearsal.patch C:/4DApp/recheck/T-AUD-61/test_t_aud_61_o2_voltage_thresholds.py C:/4DApp/recheck/T-AUD-61/before.json C:/4DApp/recheck/T-AUD-61/corpus_delta.py C:/4DApp/recheck/T-COMA-6/verdicts.py; do test -f "$p" || echo "MISSING $p"; done; echo checked
```
Expected: `checked`, and no `MISSING` line.

### Deliverables ###
1. The commit of R2 on `fix/T-AUD-61`.
2. `repo/apps/wired/audit_tasks/progress_notes/T-AUD-61.md`.
3. `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-61.md`.

### Files to touch ###
- `repo/labs/comlab/registry/rules/sensor_fault.json` (MODIFY: R2)
- `repo/labs/comlab/comlab/config/global_fault_registry.json` (MODIFY: R2)
- `repo/labs/comlab/comlab/config/kg/sensor_fault.json` (MODIFY: R2)
- `repo/apps/wired/tests/test_t_coma_15_o2_bias_direction.py` (MODIFY: R2)
- `repo/apps/wired/tests/test_t_aud_61_o2_voltage_thresholds.py` (CREATE: R2)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-61.md` (CREATE)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-61.md` (CREATE)
- `C:/4DApp/recheck/T-AUD-61/after.json` (RUNTIME: step 3 output)

### Out of scope ###
- The OBDLab zone boundary P106 (`labs/obdlab/obdlab/core/o2_normalizer.py`): its own row.
- The wiki and the docs registers.
- Pushing: Cowork pushes.

### Verification ###
In-scope gates (blocking). Run from `C:/4DApp/repo` in Git Bash.
```bash
cd C:/4DApp/repo && export PYTHONDONTWRITEBYTECODE=1 && PY=C:/4DApp/.venv/Scripts/python.exe
# 1.
(cd labs/comlab && timeout -k 5 120 $PY -m pytest -p no:cacheprovider -q registry/tests | tail -1 && timeout -k 5 280 $PY -m pytest -p no:cacheprovider -q tests | tail -1); git checkout -- labs/comlab/registry/docs/case_library.html
# 2.
timeout -k 5 200 $PY -m pytest -p no:cacheprovider -q apps/wired/tests | tail -1; timeout -k 5 60 $PY -m pytest -p no:cacheprovider -q apps/wired/tests/test_t_aud_61_o2_voltage_thresholds.py | tail -1
# 3.
(cd audit/scratch/C5 && timeout -k 5 280 $PY C:/4DApp/recheck/T-COMA-6/verdicts.py </dev/null > C:/4DApp/recheck/T-AUD-61/after.json) && timeout -k 5 60 $PY -I C:/4DApp/recheck/T-AUD-61/corpus_delta.py C:/4DApp/recheck/T-AUD-61/after.json
# 4.
git diff fix/T-AUD-60 HEAD -- labs apps/wired/tests/test_t_coma_15_o2_bias_direction.py | diff - C:/4DApp/recheck/T-AUD-61/rehearsal.patch | grep '^[<>] [-+][^-+]'
```
Expected:
- step 1: `510 passed, 5 skipped …`, then `614 passed …`.
- step 2: `193 passed …`, then `4 passed …`.
- step 3: `changed 0 of 314`, `family accuracy 224 of 314 (before 224)`, `gained 0 lost 0`.
- step 4: no output.

Repo-wide gates: steps 1-2 are the suites this change can reach (COMLab registry, COMLab, wired).
