# Result

## Status
completed

## Summary
Added `evap_idle_trim_max: -12.0` and `evap_trim_fade_ratio: 0.5` under `EVAP_CANISTER_SATURATED` (lines 552–553) in `labs/gaslab/gaslab/data/gas_lab_ontology.yaml` (R1), added `_separate_evap_by_trim_fade` in `labs/gaslab/gaslab/rule_engine.py` called directly after `_separate_o2_bias_low_by_trim` in `classify()` (R2), added the 14 unit test cases in `labs/gaslab/tests/unit/test_t_aud_1068_evap_trim_fade.py` (R3), resynced the `gaslab-code` and `wiki` registers, appended the R4 register rows (`C1620`/`C1621`, `W1832`/`W1833`) via `rows1068.py`, and rebuilt `FACTS.csv` and `FACT_MEMBERS.csv`. Verified red gate on `BASE` + R1 (`7 failed, 7 passed`), static checks (`py_compile`, `ruff`, `pyright`), full `labs/gaslab` suite (`719 passed, 1 skipped, 5 deselected`), both resyncs (`moved 4 changed 0 gone 0` and `moved 44 changed 0 gone 0`), facts build (`OK facts:` with `DESIGN_PARAMETER 823`, no `OPEN` or `CONTRADICTED`), register sweep (`49 passed`), and byte-for-byte P5 diff SHA-1 (`aefcdc61b47b7c293bfc9f29ea2c19d548c40a58`).

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| baseline + implement + verify | 2026-12-20T18:55:43Z | 2026-12-20T19:02:19Z | 6.6 | ABSENT (CLI session does not expose context %) |

## Files changed
- `labs/gaslab/gaslab/data/gas_lab_ontology.yaml` (MODIFIED: R1 — inserted `evap_idle_trim_max: -12.0` and `evap_trim_fade_ratio: 0.5` at lines 552–553)
- `labs/gaslab/gaslab/rule_engine.py` (MODIFIED: R2 — added `_separate_evap_by_trim_fade` and its call in `classify`)
- `labs/gaslab/tests/unit/test_t_aud_1068_evap_trim_fade.py` (CREATED: R3 — 14 unit test cases (a)–(d))
- `apps/wired/audit_tasks/codeaudit/candidates_gaslab.csv` (MODIFIED: R4 — written by Verification step 2 only)
- `apps/wired/audit_tasks/codeaudit/claims_gaslab.csv` (MODIFIED: R4 — written by Verification step 2 only)
- `apps/wired/audit_tasks/codeaudit/crosscheck_gaslab.csv` (MODIFIED: R4 — written by Verification step 2 only)
- `labs/gaslab/audit_tasks/wikiaudit/candidates.csv` (MODIFIED: R4 — Verification step 3 resync + appended `C1620`, `C1621`)
- `labs/gaslab/audit_tasks/wikiaudit/claims.csv` (MODIFIED: R4 — Verification step 3 resync + appended `W1832`, `W1833`)
- `labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv` (MODIFIED: R4 — appended `W1832`, `W1833` `DESIGN_PARAMETER` rows only)
- `labs/gaslab/audit_tasks/wikiaudit/FACTS.csv` (MODIFIED: R4 — written by Verification step 5 `facts/facts.py build` only)
- `labs/gaslab/audit_tasks/wikiaudit/FACT_MEMBERS.csv` (MODIFIED: R4 — written by Verification step 5 `facts/facts.py build` only)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1068.md` (CREATED: baseline, readiness, implementation, verification gate, code review, time)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1068.blocker.json` (CREATED: header-authorised soft blocker record for stale R4 prose SHAs, `stopped: false`, validated `OK`)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1068.md` (CREATED: this result)

## Commands executed
1. First action, clock start, and preconditions (`git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD`, `git merge-base HEAD audit-T-AUD-fixes-20261211`, existence check on the 7 precondition paths).
2. Baseline Verification step 1 (`labs/gaslab` `pytest -p no:cacheprovider -q`) and worktree import sanity check (`import gaslab; print(gaslab.__file__)`).
3. Read-only P2 baseline check, `git diff --stat 76c79165..HEAD`, CSV tail check, and R1 SHA-1 check.
4. Red-gate test on `BASE` (`f8ce222d`) + R1 only: `labs/gaslab` `pytest -p no:cacheprovider -q --tb=line tests/unit/test_t_aud_1068_evap_trim_fade.py`.
5. Inner-loop quality checks after R2: Verification step 8 (`git diff $BASE -- labs/gaslab/gaslab/data/gas_lab_ontology.yaml labs/gaslab/gaslab/rule_engine.py | sha1sum`), scoped `pytest`, `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`.
6. Verification steps 2–5:
   - Step 2: `C:/4DApp/.venv/Scripts/python.exe apps/wired/audit_tasks/codeaudit/resync_register.py --register gaslab-code --base $BASE --apply`
   - Step 3: `C:/4DApp/.venv/Scripts/python.exe apps/wired/audit_tasks/codeaudit/resync_register.py --register wiki --base $BASE --apply`
   - Step 4: `C:/4DApp/.venv/Scripts/python.exe C:/4DApp/recheck/scratch/sim1062/rows1068.py C:/4DApp/.agy/T-AUD-1068`
   - Step 5: `labs/gaslab/audit_tasks/wikiaudit` `C:/4DApp/.venv/Scripts/python.exe facts/facts.py build`
7. Verification steps 1 (after) and 6:
   - Step 1 (after): `labs/gaslab` `C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q`
   - Step 6: `C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q apps/wired/audit_tasks/test_t_aud_654_register_sweep.py`
8. Blocker validation (`validate_blocker_record.py`), anti-orphan search, end clock & elapsed duration computation, and final Verification steps 7 and 8 (`git status --porcelain` and `git diff $BASE -- ... | sha1sum`).

## Validation evidence
- Red gate on `BASE` (`f8ce222d`) + R1 only: `7 failed, 7 passed in 1.58s` (rc=1) — all 6 R3(a) cases and R3(c) failed returning `RICH_MIXTURE`; all 6 R3(b) cases and R3(d) passed.
- Step 1 (`labs/gaslab`):
  - Base: `705 passed, 1 skipped, 5 deselected in 31.07s` (rc=0; P1).
  - After: `719 passed, 1 skipped, 5 deselected in 32.18s` (rc=0; P1 + 14 NEW test cases, 0 failed, 0 errors).
- Step 2 (`resync_register.py --register gaslab-code --base $BASE --apply`):
  - `RESYNC gaslab-code base=f8ce222d428679182d64f7a767c7cf761f414b3a moved 4 changed 0 gone 0 claims re-keyed 4 crosscheck rows 4` (rc=0; P4).
- Step 3 (`resync_register.py --register wiki --base $BASE --apply`):
  - `RESYNC wiki base=f8ce222d428679182d64f7a767c7cf761f414b3a moved 44 changed 0 gone 0 claims re-keyed 30 crosscheck rows 0` (rc=0; P4).
- Step 4 (`rows1068.py C:/4DApp/.agy/T-AUD-1068`): `rows written` (rc=0; wrote `C1620`/`C1621` with SHAs `1efbd3bfed`/`2839fff9bb`, `W1832`/`W1833` claims and rulings).
- Step 5 (`facts/facts.py build`):
  - `OK facts: 2227 facts, 4029 claims; domain code claims 964 each in one fact; status CONFIRMED 594, DESIGN_PARAMETER 823, PARTLY 810` (rc=0; `DESIGN_PARAMETER 823`, no `OPEN` or `CONTRADICTED`).
- Step 6 (`test_t_aud_654_register_sweep.py`):
  - `49 passed in 13.84s` (rc=0; P3, 0 failed).
- Step 7 (`git status --porcelain`): shows only the 13 authorised paths in `### Files to touch ###` plus `apps/wired/audit_tasks/progress_notes/T-AUD-1068.blocker.json` (uncommitted per lane rules).
- Step 8 (`git diff $BASE -- labs/gaslab/gaslab/data/gas_lab_ontology.yaml labs/gaslab/gaslab/rule_engine.py | sha1sum`):
  - `aefcdc61b47b7c293bfc9f29ea2c19d548c40a58 *-` (rc=0; exact match to P5).
- Static checks: `py_compile` rc=0, `ruff check` rc=0, `ruff check --select S` 0 findings on `rule_engine.py` (5 expected `S101` asserts in test file), `pyright` `0 errors, 0 warnings, 0 informations` (rc=0), anti-orphan confirmed all new keys and `_separate_evap_by_trim_fade` are read/called in live paths, `validate_blocker_record.py` printed `OK`.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Every Verification step matched expected after-state: Step 1 `719 passed, 1 skipped, 5 deselected in 32.18s` (rc=0); Step 2 `RESYNC gaslab-code base=f8ce222d428679182d64f7a767c7cf761f414b3a moved 4 changed 0 gone 0 claims re-keyed 4 crosscheck rows 4` (rc=0); Step 3 `RESYNC wiki base=f8ce222d428679182d64f7a767c7cf761f414b3a moved 44 changed 0 gone 0 claims re-keyed 30 crosscheck rows 0` (rc=0); Step 4 `rows written` (rc=0); Step 5 `OK facts: 2227 facts, 4029 claims; domain code claims 964 each in one fact; status CONFIRMED 594, DESIGN_PARAMETER 823, PARTLY 810` (rc=0); Step 6 `49 passed in 13.84s` (rc=0); Step 7 lists only the authorised paths (uncommitted per lane rules); Step 8 `aefcdc61b47b7c293bfc9f29ea2c19d548c40a58 *-` (exact P5 match). |
| 2 | MET | On `BASE` (`f8ce222d`) + R1 only, `pytest -p no:cacheprovider -q --tb=line tests/unit/test_t_aud_1068_evap_trim_fade.py` returned `7 failed, 7 passed in 1.58s` (rc=1): all 6 R3(a) cases and R3(c) failed returning `RICH_MIXTURE` (failure lines recorded in `T-AUD-1068.md`), while all 6 R3(b) cases and R3(d) passed. |
| 3 | MET | `git status --porcelain` shows only the 13 paths listed in `### Files to touch ###` plus the header-authorised soft blocker record `apps/wired/audit_tasks/progress_notes/T-AUD-1068.blocker.json`; Cowork commits on promotion per lane rules. |

## Decisions the task did not specify
- **R4 prose SHAs (`8f21fe5056` / `52aa27b4d9`) vs computed SHAs (`1efbd3bfed` / `2839fff9bb`):** Followed R4 line 111 (`rows1068.py <repo root>`), R4 line 122 ("The sha is sha1 of the raw line (with its indent), first 10 hex"), and the lane instruction to run `rows1068.py`, writing `1efbd3bfed` and `2839fff9bb` so `extract_candidates.py coverage` and `check_claims.py` pass while keeping the exact R1 lines required by P5. Recorded as a soft finding (`stopped: false`) in `apps/wired/audit_tasks/progress_notes/T-AUD-1068.blocker.json`.

## Pre-existing changes preserved
None (working tree was clean at `HEAD` `f8ce222d`).

## Rollback
Restore `labs/gaslab/gaslab/data/gas_lab_ontology.yaml`, `labs/gaslab/gaslab/rule_engine.py`, `apps/wired/audit_tasks/codeaudit/{candidates,claims,crosscheck}_gaslab.csv`, and `labs/gaslab/audit_tasks/wikiaudit/{candidates,claims,RULINGS,FACTS,FACT_MEMBERS}.csv` from `HEAD` (`f8ce222d`), and remove `labs/gaslab/tests/unit/test_t_aud_1068_evap_trim_fade.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-1068.md`, `apps/wired/audit_tasks/progress_notes/T-AUD-1068.blocker.json`, and `apps/wired/audit_tasks/results/RESULT_T-AUD-1068.md`.

## Remaining risks or uncertainties
None. Out-of-scope items (`gaslab/ranking.py`, `resolution.py`, EVAP box bands, wiki, and `Vault/`) remain untouched.
