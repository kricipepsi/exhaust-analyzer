# Result

## Status
completed

## Summary
Added `maf_evap_trim_max: -12.0` under `EGR_STUCK_OPEN` (line 519, SHA-1 `5ef6e876a9`) in `labs/gaslab/gaslab/data/gas_lab_ontology.yaml` (R1), added `_separate_egr_evap_by_maf_trim` in `labs/gaslab/gaslab/rule_engine.py` called directly after `_separate_o2_bias_low_by_trim` in `classify()` (R2), added the 8 unit test cases in `labs/gaslab/tests/unit/test_t_aud_1060_egr_evap_maf_trim.py` (R3), resynced the `gaslab-code` and `wiki` registers, appended the three R4 rows (`C1619`, `W1831`, `W1831`), and rebuilt `FACTS.csv` and `FACT_MEMBERS.csv`. Verified red gate on `BASE` + R1 (`2 failed, 6 passed`), strategy-drop mutant check, static checks (`py_compile`, `ruff`, `pyright`), full `labs/gaslab` suite (`690 passed, 1 skipped, 5 deselected`), both resyncs (`moved 4 changed 0 gone 0` and `moved 65 changed 0 gone 0`), facts build (`OK facts:` with `DESIGN_PARAMETER 820`, no `OPEN` or `CONTRADICTED`), and register sweep (`49 passed`).

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| baseline + implement + verify | 2026-12-20T15:03:59Z | 2026-12-20T15:08:29Z | 4.5 | ABSENT (CLI session does not expose context %) |

## Files changed
- `labs/gaslab/gaslab/data/gas_lab_ontology.yaml` (MODIFIED: R1 — inserted `maf_evap_trim_max: -12.0` at line 519)
- `labs/gaslab/gaslab/rule_engine.py` (MODIFIED: R2 — added `_separate_egr_evap_by_maf_trim` and its call in `classify`)
- `labs/gaslab/tests/unit/test_t_aud_1060_egr_evap_maf_trim.py` (CREATED: R3 — 8 unit test cases (a)–(d))
- `apps/wired/audit_tasks/codeaudit/candidates_gaslab.csv` (MODIFIED: R4 — written by Verification step 2 only)
- `apps/wired/audit_tasks/codeaudit/claims_gaslab.csv` (MODIFIED: R4 — written by Verification step 2 only)
- `apps/wired/audit_tasks/codeaudit/crosscheck_gaslab.csv` (MODIFIED: R4 — written by Verification step 2 only)
- `labs/gaslab/audit_tasks/wikiaudit/candidates.csv` (MODIFIED: R4 — Verification step 3 resync + appended `C1619`)
- `labs/gaslab/audit_tasks/wikiaudit/claims.csv` (MODIFIED: R4 — Verification step 3 resync + appended `W1831`)
- `labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv` (MODIFIED: R4 — appended `W1831` `DESIGN_PARAMETER` row only)
- `labs/gaslab/audit_tasks/wikiaudit/FACTS.csv` (MODIFIED: R4 — written by Verification step 5 `facts/facts.py build` only)
- `labs/gaslab/audit_tasks/wikiaudit/FACT_MEMBERS.csv` (MODIFIED: R4 — written by Verification step 5 `facts/facts.py build` only)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1060.md` (CREATED: baseline, readiness, implementation, verification gate, code review, time)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1060.md` (CREATED: this result)

## Commands executed
1. First action, preconditions, and worktree import check (`git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD`, existence check on the 7 precondition paths, `import gaslab; print(gaslab.__file__)` with `PYTHONPATH=$PWD\labs\gaslab`).
2. `git log -n 5 --oneline` and baseline Verification step 1 (`labs/gaslab` `pytest -p no:cacheprovider -q`).
3. Read-only `git diff --stat 386bd5af..HEAD -- labs/gaslab/ apps/wired/audit_tasks/codeaudit/`, P2 baseline/candidate-survival check, SHA-1 check on the R1 line, and CSV header/line-ending check.
4. Red-gate test on `BASE` (`50ed0fb1`) + R1 only: R1 line 519 & SHA-1 check, then `labs/gaslab` `pytest -p no:cacheprovider -q --tb=line tests/unit/test_t_aud_1060_egr_evap_maf_trim.py`.
5. Inner-loop static & unit checks after R2: scoped `pytest`, `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`, anti-orphan search, in-memory strategy-drop mutant check, and dry-run previews of `resync_register.py` for `gaslab-code` and `wiki`.
6. Verification steps 1–7:
   - Step 2: `C:/4DApp/.venv/Scripts/python.exe apps/wired/audit_tasks/codeaudit/resync_register.py --register gaslab-code --base 386bd5af --apply`
   - Step 3: `C:/4DApp/.venv/Scripts/python.exe apps/wired/audit_tasks/codeaudit/resync_register.py --register wiki --base 386bd5af --apply`
   - Step 4: Python `csv.writer(..., lineterminator="\n")` append of R4 rows to `candidates.csv`, `claims.csv`, `RULINGS.csv`
   - Step 5: `labs/gaslab/audit_tasks/wikiaudit` `C:/4DApp/.venv/Scripts/python.exe facts/facts.py build`
   - Step 1 (after): `labs/gaslab` `C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q`
   - Step 6: `C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q apps/wired/audit_tasks/test_t_aud_654_register_sweep.py`
   - Step 7: `git status --porcelain`

## Validation evidence
- Red gate on `BASE` (`50ed0fb1`) + R1 only: `2 failed, 6 passed in 0.53s` (rc=1) — both R3(a) cases (`-20.0`, `-12.0`) failed returning `EGR_STUCK_OPEN` instead of `EVAP_CANISTER_SATURATED`; both R3(b), all three R3(c), and R3(d) passed.
- Strategy-drop mutant check (in-memory): all three R3(c) cases (`MAP_ONLY_SPEED_DENSITY`, `DUAL_MAF_MAP_CROSSCHECK`, `UNKNOWN` at trim `-20.0`) returned `EVAP_CANISTER_SATURATED`, failing the `EGR_STUCK_OPEN` guard.
- Step 1 (`labs/gaslab`):
  - Base: `682 passed, 1 skipped, 5 deselected in 29.53s` (rc=0; P1).
  - After: `690 passed, 1 skipped, 5 deselected in 30.28s` (rc=0; P1 + 8 NEW test cases, 0 failed, 0 errors).
- Step 2 (`resync_register.py --register gaslab-code --base 386bd5af --apply`):
  - `RESYNC gaslab-code base=386bd5af moved 4 changed 0 gone 0 claims re-keyed 4 crosscheck rows 4` (rc=0; P4).
- Step 3 (`resync_register.py --register wiki --base 386bd5af --apply`):
  - `RESYNC wiki base=386bd5af moved 65 changed 0 gone 0 claims re-keyed 43 crosscheck rows 0` (rc=0; P4).
- Step 4: appended `C1619` (`candidates.csv`), `W1831` (`claims.csv`), and `W1831` (`RULINGS.csv`).
- Step 5 (`facts/facts.py build`):
  - `OK facts: 2224 facts, 4023 claims; domain code claims 964 each in one fact; status CONFIRMED 594, DESIGN_PARAMETER 820, PARTLY 810` (rc=0; `DESIGN_PARAMETER 820`, no `OPEN` or `CONTRADICTED`).
- Step 6 (`test_t_aud_654_register_sweep.py`):
  - `49 passed in 13.26s` (rc=0; P3, 0 failed).
- Step 7 (`git status --porcelain`): shows only the 13 authorised paths in `### Files to touch ###` (no commits per lane rules).
- Static checks: `py_compile` rc=0, `ruff check` rc=0, `ruff check --select S` 0 findings on `rule_engine.py`, `pyright` `0 errors, 0 warnings, 0 informations` (rc=0), anti-orphan confirmed both `maf_evap_trim_max` and `_separate_egr_evap_by_maf_trim` are read in live paths.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Every Verification step matched expected after-state: Step 1 `690 passed, 1 skipped, 5 deselected in 30.28s` (rc=0); Step 2 `RESYNC gaslab-code base=386bd5af moved 4 changed 0 gone 0 claims re-keyed 4 crosscheck rows 4` (rc=0); Step 3 `RESYNC wiki base=386bd5af moved 65 changed 0 gone 0 claims re-keyed 43 crosscheck rows 0` (rc=0); Step 4 appended the 3 R4 rows; Step 5 `OK facts: 2224 facts, 4023 claims; domain code claims 964 each in one fact; status CONFIRMED 594, DESIGN_PARAMETER 820, PARTLY 810` (rc=0); Step 6 `49 passed in 13.26s` (rc=0); Step 7 lists only the 13 authorised paths (uncommitted per lane rules). |
| 2 | MET | On `BASE` (`50ed0fb1`) + R1 only, `pytest -p no:cacheprovider -q --tb=line tests/unit/test_t_aud_1060_egr_evap_maf_trim.py` returned `2 failed, 6 passed in 0.53s` (rc=1): both R3(a) cases (`-20.0`, `-12.0`) failed returning `EGR_STUCK_OPEN` (failure lines recorded in `T-AUD-1060.md`), while R3(b), R3(c), and R3(d) passed. |
| 3 | MET | `git status --porcelain` shows only the 13 paths listed in `### Files to touch ###`; Cowork commits on promotion per lane rules. |

## Decisions the task did not specify
- Passed `--base 386bd5af` to `resync_register.py` per the Verification block; confirmed via `git diff --stat 386bd5af..HEAD -- labs/gaslab/ apps/wired/audit_tasks/codeaudit/` that `HEAD` (`50ed0fb1`) and `386bd5af` are identical on all touched code, ontology, and register files.

## Pre-existing changes preserved
None (working tree was clean at `HEAD` `50ed0fb1`).

## Rollback
Restore `labs/gaslab/gaslab/data/gas_lab_ontology.yaml`, `labs/gaslab/gaslab/rule_engine.py`, `apps/wired/audit_tasks/codeaudit/{candidates,claims,crosscheck}_gaslab.csv`, and `labs/gaslab/audit_tasks/wikiaudit/{candidates,claims,RULINGS,FACTS,FACT_MEMBERS}.csv` from `HEAD` (`50ed0fb1`), and remove `labs/gaslab/tests/unit/test_t_aud_1060_egr_evap_maf_trim.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-1060.md`, and `apps/wired/audit_tasks/results/RESULT_T-AUD-1060.md`.

## Remaining risks or uncertainties
None. Out-of-scope items (`EVAP_CANISTER_SATURATED` box, `resolution.py`, `ranking.py`, `composition.py`, and `Vault/`) remain untouched.
