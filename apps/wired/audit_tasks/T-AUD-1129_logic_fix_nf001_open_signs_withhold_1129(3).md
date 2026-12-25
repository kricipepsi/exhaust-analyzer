### Routing ###
`audit`, row T-AUD-1129 (ledger `repo/apps/wired/audit_tasks/PROGRESS.md`; audit A1 of 2026-12-24, OBDLab F03, DTCLab
D07). Code-and-test row in the app clone `C:/4DApp/repo`, on branch `audit-T-AUD-fixes-20261211`, which already exists.
- **Test length: 2/5.** The comlab, wired and ui suites, the v7 run and the register sweep (about 2 min in parallel).
- **Runs real compute: NO.**
- **Expected wall-clock: 25 min.** Stop rule: at 60 min, keep what passes, write `## Time` and a partial
  RESULT, then stop.
- **Plan: NONE.**
- **Overnight:** yes.
- **Skills:** `C:/4DApp/.claude/skills/writing-4dapp-python-code/SKILL.md`.

### Goal ###
Clean gas must not certify a car healthy while the car itself reports an open fault: a pending code, the MIL on, a
stored, pending or permanent code count above zero, or a failed monitor (Mode $06 margin below zero). Today each of
these certifies the car with NF-001 and a green banner (P1). After the row, NF-001 does not fire on any of them, and with no rule
firing the reading is not healthy. Done is `### Verification ###` as expected.

### Pinned values ###
| id | value | population | command |
|---|---|---|---|
| P1 | today NF-001 0.93 `banner=success` for pending P0301, MIL only, flashing MIL, 3 stored codes counted, monitor margin -12; after: `OPTIMAL_HEALTH 0.00 ABST banner=info` for all five; `healthy` stays NF-001 0.93 success | form end to end | `C:/4DApp/recheck/scratch/audit_20261224/astra/form_e2e.py` |
| P2 | R3 file: `14 failed, 4 passed` on the base; `18 passed` after | `test_t_aud_1129_health_withheld.py` | Verification step 1 |
| P3 | comlab `1570 passed, 5 skipped` before; `1588 passed, 5 skipped` after | `labs/comlab` at `fd16e572` | Verification step 2 |
| P4 | wired `393 passed` before and after | `apps/wired` at `fd16e572` | Verification step 3 |
| P5 | `Accuracy Cases: 132/274` before and after | v7 suite at `fd16e572` | Verification step 4 |
| P6 | register sweep `49 passed` before and after | `test_t_aud_654_register_sweep.py` | Verification step 6 |
| P7 | ui `189 passed` before and after | `apps/ui` at `fd16e572` | Verification step 8 |

### Rulings that bind ###
- **R1 Meaning.** A code, the MIL or a failed monitor is the car's own report of a fault; a catalyst can clean the
  tailpipe gas around it. So any of them withholds the clean verdict. A margin from 0 up to the C9 confirm bar (10) is a
  passing monitor, not a fault: it does not withhold NF-001. A confirmed or permanent code is already handled (the
  `only_codes` row and T-AUD-1186); do not change that path.
- **R2 Code.** Rehearsed as `C:/4DApp/recheck/scratch/t1129/patch_1129.diff` (made by
  `C:/4DApp/recheck/scratch/t1129/patch.py`); read it as the reference and write the edit yourself, all in
  `labs/comlab/registry/integration_shim.py`:
  (a) a pure function `_health_contradicted(obs: _Observation) -> bool`, directly above `_reads_healthy`: True when
      `obs.pending_dtcs` is non-empty, `obs.active_mil is True`, any of the `obd_pids` `stored_dtc_count`,
      `pending_dtc_count`, `permanent_dtc_count` is present and `> 0`, or `mode06_min_margin_pct` is present and `< 0`.
      Docstring names T-AUD-1129. Absent values never contradict health.
  (b) `_score_rule`: the NF-001 line becomes
      `if rule.rule_id == "NF-001" and (_trims_contradict_health(obs) or _health_contradicted(obs)):` (returns `None`).
  (c) `_reads_healthy`: add `and not _health_contradicted(obs)` after `and not _trims_contradict_health(obs)`.
  Keep every line at 120 characters or fewer.
- **R3 Tests.** New file `repo/labs/comlab/registry/tests/test_t_aud_1129_health_withheld.py`: copy verbatim from
  `C:/4DApp/recheck/scratch/t1129/test_t_aud_1129_health_withheld.py` (14 NEW, 4 PIN; P2). Mutants the tests must kill:
  no pending check (`pending_code` fails); no MIL check (`mil_on` fails); count `> 1` for `> 0` (`stored_count_1`,
  `pending_count`, `permanent_count` fail); margin `<= 0` for `< 0` (PIN `margin_0` fails); no call in `_reads_healthy`
  (`test_open_count_or_monitor_is_not_healthy` fails).
- **R4 Register.** `integration_shim.py` is in the `comlab-code` register. After the last source edit run Verification
  step 5 once. Rehearsed: `RESYNC comlab-code ... moved 28 changed 0 gone 0`; then claims OK and the sweep `49 passed`.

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
2. The 14 NEW cases of R3 fail on `BASE` and pass after; the 4 PIN cases pass on both.
3. This row's commits touch only paths named in `### Files to touch ###`.

### Context ###
A mechanic who sees green sends the car away; an open code or a lit MIL means it is not healthy, whatever the tailpipe
reads. If a choice is left open, take the one that abstains rather than certifies.

### Preconditions ###
```bash
cd C:/4DApp/repo && for p in labs/comlab/registry/integration_shim.py C:/4DApp/recheck/scratch/t1129/patch_1129.diff C:/4DApp/recheck/scratch/t1129/test_t_aud_1129_health_withheld.py apps/wired/audit_tasks/codeaudit/resync_register.py; do test -f "$p" || echo "MISSING $p"; done; echo checked
```
Expected: `checked`, and no `MISSING` line.

### Deliverables ###
1. The R2 edits, the R3 test and the R4 register rows (commit 1).
2. `repo/apps/wired/audit_tasks/progress_notes/T-AUD-1129.md` and `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-1129.md`
   (commit 2).

### Files to touch ###
- `repo/labs/comlab/registry/integration_shim.py` (MODIFY: R2)
- `repo/labs/comlab/registry/tests/test_t_aud_1129_health_withheld.py` (CREATE)
- `repo/apps/wired/audit_tasks/codeaudit/candidates_comlab.csv` (MODIFY: by step 5 only)
- `repo/apps/wired/audit_tasks/codeaudit/claims_comlab.csv` (MODIFY: by step 5 only)
- `repo/apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` (MODIFY: by step 5 only)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-1129.md` (CREATE)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-1129.md` (CREATE)

### Out of scope ###
- A text that names which open sign withheld the verdict: T-AUD-1259 owns it (this row only withholds).
- The red stop for a flashing MIL with a misfire code (`fault_atlas_router.py::apply_catalyst_damage_override`):
  T-AUD-1148 owns it.
- `_override_boost` and the C9 confirm path bypassing NF-001's own gates: T-AUD-1130 owns them.
- The narrowband 0.85 V branch and NF-002: not this row.

### Verification ###
In-scope gates (blocking). Run in Git Bash from `C:/4DApp/repo`; `$PY` is `C:/4DApp/.venv/Scripts/python.exe`. Steps 2-4 and 8
may run at the same time.
```bash
cd C:/4DApp/repo; PY=C:/4DApp/.venv/Scripts/python.exe; BASE=$(git rev-parse HEAD); export PYTHONDONTWRITEBYTECODE=1
# 1.
(cd labs/comlab && timeout -k 10 200 $PY -m pytest -p no:cacheprovider -q registry/tests/test_t_aud_1129_health_withheld.py 2>&1 | tail -1)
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
