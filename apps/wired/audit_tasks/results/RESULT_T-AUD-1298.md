# Result

## Status
completed

## Summary
Deleted the four contradicted VIN data rows of G2 (`T-AUD-1298`, closing T-AUD-1214, T-AUD-1215, and T-AUD-1216) from `labs/vinlab/vinlab/data/vds_engine_map.csv` and `labs/vinlab/vinlab/data/wmi.csv`, and added regression tests in `labs/vinlab/tests/unit/test_t_aud_1298_unsourced_rows.py` (red-gated on BASE `c42fa3fb` before deleting the rows). All in-scope verification steps passed with LF line endings preserved and zero unrelated changes. Worktree changes are left uncommitted for Cowork promotion per `T-AUD-1298.go.txt` (git branch/log paste skipped per lane rule).

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-26T19:06:35Z | 2026-12-26T19:09:07Z | 2.5 | ABSENT |

## Files changed
- `labs/vinlab/vinlab/data/vds_engine_map.csv` (MODIFY: deleted 3 lines — `CHRYSLER,ACB6B,,K,3.7,4,,PORT_INJECTION,1.000`, `CHRYSLER,ACB6K,,K,3.7,4,,PORT_INJECTION,1.000`, `SUBARU,GD706,,EJ20,2.0,4,,PORT_INJECTION,1.000`; LF preserved: `CRLF: 0 LF: 12985`)
- `labs/vinlab/vinlab/data/wmi.csv` (MODIFY: deleted 1 line — `000,VOLKSWAGEN,,modern`; LF preserved: `CRLF: 0 LF: 13384`)
- `labs/vinlab/tests/unit/test_t_aud_1298_unsourced_rows.py` (CREATE: R2 regression tests)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1298.md` (CREATE)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1298.md` (CREATE)

## Commands executed
- First action baseline: `Select-String` counts on both CSVs, `git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD`
- BASE P1 decode: `vinlab.decode` for the 4 VINs with `PYTHONPATH=C:\4DApp\.agy\T-AUD-1298\labs\vinlab`
- Red gate: `pytest -p no:cacheprovider -q tests/unit/test_t_aud_1298_unsourced_rows.py` (on BASE)
- Static checks on new test file: `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`
- Line-ending check and `git diff` on both CSV files
- Verification step 1: `Select-String` counts on both CSVs
- Verification step 2: `vinlab.decode` for the 4 VINs with `PYTHONPATH=C:\4DApp\.agy\T-AUD-1298\labs\vinlab`
- Verification step 3: `labs/vinlab` `pytest -p no:cacheprovider -q tests` with `PYTHONPATH=C:\4DApp\.agy\T-AUD-1298\labs\vinlab`
- Verification step 4: `apps/wired` `pytest -p no:cacheprovider -q` with `PYTHONPATH=C:\4DApp\.agy\T-AUD-1298\labs\vinlab`
- Verification step 5: `apps/wired` `v7/run_suite.py` with `PYTHONPATH=C:\4DApp\.agy\T-AUD-1298\labs\vinlab`
- Verification step 6: `git status --porcelain`

## Validation evidence
- **BASE (P1)** at `c42fa3fb`:
  - `JF1GD70635L506644 Subaru 2005 HIGH 1.994`
  - `1C3ACB6K08N292221 CHRYSLER 2008 PARTIAL 3.7`
  - `1C3ACB6B08N123456 CHRYSLER 2008 PARTIAL 3.7`
  - `000000127A2819095 VOLKSWAGEN 2010 PARTIAL 0.8`
- **Red gate (before CSV edits):** `4 failed in 0.40s` (`HIGH != NONE`, `PARTIAL != NONE`, `PARTIAL != NONE`, `Failed: DID NOT RAISE VINDecodeError`).
- **Static checks (new test file):** `py_compile` exit 0; `ruff check` `All checks passed!`; `pyright` `0 errors, 0 warnings, 0 informations`; `ruff check --select S` reported only 3 `S101` (`assert`) notices expected in a pytest file.
- **Step 1:** `vds_engine_map.csv` count `0`; `wmi.csv` count `0`.
- **Step 2 (P2):**
  - `vinlab.__file__: C:\4DApp\.agy\T-AUD-1298\labs\vinlab\vinlab\__init__.py`
  - `JF1GD70635L506644 Subaru 2005 NONE 0.0`
  - `1C3ACB6K08N292221 CHRYSLER 2008 NONE 0.0`
  - `1C3ACB6B08N123456 CHRYSLER 2008 NONE 0.0`
  - `000000127A2819095 VINDecodeError`
- **Step 3 (P3):** `461 passed, 8 skipped in 9.23s` (`EXIT:0`).
- **Step 4 (P4):** `391 passed in 92.03s (0:01:32)` (`EXIT:0`).
- **Step 5 (P4):** `Accuracy Cases: 128/270 passed (47.41%)` (`EXIT:0`).
- **Step 6:** only the 5 paths in `### Files to touch ###` shown by `git status --porcelain`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | P1 confirmed on BASE `c42fa3fb` (recorded in progress note); P2 confirmed in Verification step 2 (`Subaru 2005 NONE 0.0`, `CHRYSLER 2008 NONE 0.0`, `CHRYSLER 2008 NONE 0.0`, `VINDecodeError`). |
| 2 | MET | Verification step 3: `461 passed, 8 skipped in 9.23s` (`EXIT:0`), equal to BASE `457 passed, 8 skipped` + 4 new R2 tests, 0 failed. |
| 3 | MET | Verification step 4: `391 passed in 92.03s (0:01:32)` (`EXIT:0`), 0 failed. Verification step 5: `Accuracy Cases: 128/270 passed (47.41%)` (`EXIT:0`). |
| 4 | MET | Verification step 6: `git status --porcelain` shows only the 5 paths of `### Files to touch ###`. |

## Decisions the task did not specify
- Imported `VINDecodeError` from `vinlab` (re-exported in `labs/vinlab/vinlab/__init__.py` from `vinlab/decoder.py:40`).
- Followed `T-AUD-1298.go.txt` lane overrides: worked on `agy/T-AUD-1298`, skipped `git commit`/`git push`/`git switch`/`git checkout` and RESULT branch/log paste, set `PYTHONPATH=C:\4DApp\.agy\T-AUD-1298\labs\vinlab` for all Python/pytest runs, and skipped extra shell checks beyond `### Verification ###` at the end.

## Pre-existing changes preserved
- Clean tree at start (`git status --porcelain` returned empty); no pre-existing changes to preserve.

## Rollback
- Revert the 2 CSV edits and remove the 3 created files (`git checkout -- labs/vinlab/vinlab/data/vds_engine_map.csv labs/vinlab/vinlab/data/wmi.csv` and delete the new test, progress note, and RESULT files). Not run.

## Remaining risks or uncertainties
- `labs/vinlab/tools/build_vds_map.py` can re-emit the deleted rows on a future rebuild; a regression guard in the builder is explicitly out of scope for this task (a later row).
