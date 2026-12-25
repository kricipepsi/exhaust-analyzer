### Routing ###
`audit`, row T-AUD-1148 (ledger `repo/apps/wired/audit_tasks/PROGRESS.md`; COMLab audit C10 of 2026-12-24, DTCLab
D06). Code-and-test row in the app clone `C:/4DApp/repo`, on branch `audit-T-AUD-fixes-20261211`, which already exists.
- **Test length: 2/5.** The comlab, wired and ui suites, the v7 run and the register sweep (about 2 min in parallel).
- **Runs real compute: NO.**
- **Expected wall-clock: 25 min.** Stop rule: at 60 min, keep what passes, write `## Time` and a partial
  RESULT, then stop.
- **Plan: NONE.**
- **Overnight:** yes.
- **Skills:** `C:/4DApp/.claude/skills/writing-4dapp-python-code/SKILL.md`.

### Goal ###
A flashing MIL is the warning the car gives for misfire likely to damage the catalyst (P1). Today only a
confirmed P0300-P0312 with the flashing lamp forces `CRITICAL_IMMEDIATE_STOP`; the lamp alone, or with a pending,
permanent or P0314/P0316 code, does not (P2). After the row, a flashing MIL forces the red stop on a car with a
catalyst, with or without a code. Done is `### Verification ###` as expected.

### Pinned values ###
| id | value | population | command |
|---|---|---|---|
| P1 | "The MI must operate in a distinct warning mode, e. g. a flashing light, under any period during which engine misfire occurs at a level likely to cause catalyst damage" | 98/69/EC Annex XI 3.3.3 | `C:/4DApp/library/topics/01_exhaust_gas_analysis/trade/eudr-1998-69.md` line 3990 |
| P2 | R3 file: `5 failed, 2 passed` on the base; `7 passed` after | `apps/ui/tests/test_t_aud_1148_flashing_mil_stop.py` | Verification step 1 |
| P3 | comlab `1588 passed, 5 skipped` before and after | `labs/comlab` at `299a43c8` | Verification step 2 |
| P4 | wired `393 passed` before and after (the coma-7 PIN of 3 cases becomes 1 PIN + 2 NEW) | `apps/wired` at `299a43c8` | Verification step 3 |
| P5 | `Accuracy Cases: 132/274` before and after | v7 suite at `299a43c8` | Verification step 4 |
| P6 | register sweep `49 passed` before and after | `test_t_aud_654_register_sweep.py` | Verification step 6 |
| P7 | ui `189 passed` before; `196 passed` after | `apps/ui` at `299a43c8` | Verification step 8 |

### Rulings that bind ###
- **R1 Meaning.** The flashing lamp itself is the evidence (P1); a code is not needed. The `has_catalyst` gate
  (T-AUD-671 D10) stays: no catalyst, no catalyst damage. A steady MIL does not force the stop.
- **R2 Code.** Rehearsed as `C:/4DApp/recheck/scratch/t1148/patch_1148.diff` (made by
  `C:/4DApp/recheck/scratch/t1148/patch.py`); read it as the reference and write the edits yourself.
  (a) `labs/comlab/comlab/core/fault_atlas_router.py::FaultAtlasRouter.apply_catalyst_damage_override`: delete the
      `has_p030x` line and its `if not has_p030x: return analytics_result`; the docstring says the flashing MIL forces the
      stop with or without a code (T-AUD-1148, 98/69/EC Annex XI 3.3.3). Keep `_P030X_RE` (tests import it).
  (b) `labs/comlab/tests/unit/test_fault_atlas_router.py::test_catalyst_override_no_trigger_without_p030x` becomes
      `test_catalyst_override_triggers_without_p030x` and asserts `CRITICAL_IMMEDIATE_STOP` (the old PIN encodes the
      fault).
  (c) `apps/wired/tests/test_t_coma_7_catalyst_override.py::test_override_needs_both_conditions` becomes
      `test_steady_mil_is_not_forced_to_critical` (PIN: steady MIL with P0301) and a NEW
      `test_flashing_mil_without_misfire_code_forces_critical` over `["P0171"]` and `[]`.
- **R3 Tests.** New file `repo/apps/ui/tests/test_t_aud_1148_flashing_mil_stop.py`: copy verbatim from
  `C:/4DApp/recheck/scratch/t1148/test_t_aud_1148_flashing_mil_stop.py` (5 NEW, 2 PIN; P2). Mutants the tests must
  kill: the P030x gate kept (all 5 NEW fail); the `mil_flashing` check dropped (the steady-MIL PIN fails).
- **R4 Register.** `fault_atlas_router.py` is in the `comlab-code` register. After the last source edit run Verification
  step 5 once. Rehearsed: `RESYNC comlab-code ... moved 14 changed 0 gone 0`.

### First action ###
```bash
cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD
```
Expected:
- no `git status` line;
- branch `audit-T-AUD-fixes-20261211`;
- a short sha (record it as `BASE`).

Then copy the R3 test file and run Verification step 1 on the base: P2 before (paste the summary line).

### Success criteria ###
1. Every Verification step prints the after-state it names.
2. The 5 NEW cases of R3 fail on `BASE` and pass after; the 2 PIN cases pass on both.
3. This row's commits touch only paths named in `### Files to touch ###`.

### Context ###
A flashing MIL means "stop driving now": raw fuel is burning in the catalyst. If a choice is left open, take the
one that shows the red stop.

### Preconditions ###
```bash
cd C:/4DApp/repo && for p in labs/comlab/comlab/core/fault_atlas_router.py labs/comlab/tests/unit/test_fault_atlas_router.py apps/wired/tests/test_t_coma_7_catalyst_override.py C:/4DApp/recheck/scratch/t1148/patch_1148.diff C:/4DApp/recheck/scratch/t1148/test_t_aud_1148_flashing_mil_stop.py; do test -f "$p" || echo "MISSING $p"; done; echo checked
```
Expected: `checked`, and no `MISSING` line.

### Deliverables ###
1. The R2 edits, the R3 test and the R4 register rows (commit 1).
2. `repo/apps/wired/audit_tasks/progress_notes/T-AUD-1148.md` and `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-1148.md`
   (commit 2).

### Files to touch ###
- `repo/labs/comlab/comlab/core/fault_atlas_router.py` (MODIFY: R2a)
- `repo/labs/comlab/tests/unit/test_fault_atlas_router.py` (MODIFY: R2b)
- `repo/apps/wired/tests/test_t_coma_7_catalyst_override.py` (MODIFY: R2c)
- `repo/apps/ui/tests/test_t_aud_1148_flashing_mil_stop.py` (CREATE)
- `repo/apps/wired/audit_tasks/codeaudit/candidates_comlab.csv` (MODIFY: by step 5 only)
- `repo/apps/wired/audit_tasks/codeaudit/claims_comlab.csv` (MODIFY: by step 5 only)
- `repo/apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` (MODIFY: by step 5 only)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-1148.md` (CREATE)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-1148.md` (CREATE)

### Out of scope ###
- The documents that state the old two-condition rule (wiki 07 §RULE_CAT_OVERRIDE, ADR-0010, COMLab_LLD,
  DTC_VOCABULARY): T-AUD-1260 owns them.
- Misfire gas with no code and no flashing lamp: not this row (no lamp, no override).
- The `has_catalyst` gate: T-AUD-671 (closed, `repo/apps/wired/audit_tasks/PROGRESS_ERA7.md`) owns it.

### Verification ###
In-scope gates (blocking). Run in Git Bash from `C:/4DApp/repo`; `$PY` is `C:/4DApp/.venv/Scripts/python.exe`. Steps 2-4 and 8
may run at the same time.
```bash
cd C:/4DApp/repo; PY=C:/4DApp/.venv/Scripts/python.exe; BASE=$(git rev-parse HEAD); export PYTHONDONTWRITEBYTECODE=1
# 1.
(cd apps/ui && timeout -k 10 200 $PY -m pytest -p no:cacheprovider -q tests/test_t_aud_1148_flashing_mil_stop.py 2>&1 | tail -1)
# 2.
(cd labs/comlab && timeout -k 10 290 $PY -m pytest -p no:cacheprovider -q 2>&1 | tail -1); git restore labs/comlab/registry/docs/case_library.html
# 3.
(cd apps/wired && timeout -k 10 290 $PY -m pytest -p no:cacheprovider -q 2>&1 | tail -1)
# 4.
(cd apps/wired && timeout -k 10 290 $PY v7/run_suite.py 2>&1 | grep "Accuracy Cases")
# 5.
for r in gaslab-code comlab-code rest-code; do PYTHONIOENCODING=utf-8 timeout -k 10 90 $PY -I apps/wired/audit_tasks/codeaudit/resync_register.py --register $r --base $BASE --apply | tail -1; done
# 6.
timeout -k 10 200 $PY -m pytest -p no:cacheprovider -q apps/wired/audit_tasks/test_t_aud_654_register_sweep.py 2>&1 | tail -1
# 7.
git status --porcelain
# 8.
(cd apps/ui && timeout -k 10 290 $PY -m pytest -p no:cacheprovider -q tests 2>&1 | tail -1)
```
Expected:
- Step 1: P2 after, no `failed`.
- Step 2: P3 after, no `failed` or `error`; the case library restored.
- Step 3: P4, no `failed`.
- Step 4: P5; below `132/274` is a hand-back stop (b).
- Step 5: three lines, `RESYNC gaslab-code`, `RESYNC comlab-code`, `RESYNC rest-code`, each with `gone 0`.
- Step 6: P6, no `failed`.
- Step 7: only paths of `### Files to touch ###`. Never commit others.
- Step 8: P7, no `failed`.
