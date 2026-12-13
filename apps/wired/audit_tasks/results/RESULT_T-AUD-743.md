# Result

## Status
completed

## Summary
Updated `labs/comlab/pyproject.toml` to `requires-python = ">=3.11"` (R1; all other lab and app `pyproject.toml` manifests were already `>=3.11` or higher). Moved test and lint tools (`pytest`, `pytest-cov`, `bandit`, `pyright`, `ruff`) out of `labs/{comlab,dnalab,symptomlab,vinlab}/requirements.txt` into sibling `requirements-dev.txt` files starting with `-r requirements.txt`, and aligned `labs/symptomlab/requirements.txt` `pyyaml` spec to `pyyaml` matching `labs/symptomlab/pyproject.toml` (R2). Confirmed neither root `requirements.txt` nor `render.yaml` reads any lab `requirements.txt` (R3).

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-13T22:59:25Z | 2026-12-13T23:01:18Z | 1.9 | ABSENT |

## Files changed
- Modified:
  - `labs/comlab/pyproject.toml`
  - `labs/comlab/requirements.txt`
  - `labs/dnalab/requirements.txt`
  - `labs/symptomlab/requirements.txt`
  - `labs/vinlab/requirements.txt`
- Created:
  - `labs/comlab/requirements-dev.txt`
  - `labs/dnalab/requirements-dev.txt`
  - `labs/symptomlab/requirements-dev.txt`
  - `labs/vinlab/requirements-dev.txt`
  - `apps/wired/audit_tasks/progress_notes/T-AUD-743.md`
  - `apps/wired/audit_tasks/results/RESULT_T-AUD-743.md`

## Commands executed
1. First action & preconditions check (`git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD`, `requires-python` scan across `labs/*/pyproject.toml` and `apps/*/pyproject.toml`, `requirements` scan across `requirements.txt` and `render.yaml`, precondition file existence checks).
2. Baseline probes: `F-P5-5.py` and `F-P5-7.py` with `C:/4DApp/.venv/Scripts/python.exe -X utf8 -B`.
3. Post-edit probes: `F-P5-5.py` and `F-P5-7.py` with `C:/4DApp/.venv/Scripts/python.exe -X utf8 -B`.
4. Root dry-run: `C:/4DApp/.venv/Scripts/python.exe -m pip install --dry-run -r requirements.txt`.
5. COMLab pytest: `PYTHONDONTWRITEBYTECODE=1`, `PYTHONPATH=C:\4DApp\.agy\T-AUD-743\labs\comlab`, `C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q registry tests` from `labs/comlab`, followed by `git restore labs/comlab/registry/docs/case_library.html`.
6. VINLab pytest: `PYTHONDONTWRITEBYTECODE=1`, `PYTHONPATH=C:\4DApp\.agy\T-AUD-743\labs\vinlab`, `C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q` from `labs/vinlab`.
7. Diff and status checks: `git diff HEAD`, `git diff HEAD --stat`, `git status --porcelain`.

## Validation evidence
- Step 1 (`F-P5-5.py`):
  - Before: `requires-python '>=3.10'; 3.11+ stdlib imports in shipped comlab/registry code: 3 e.g. ['labs/comlab/comlab/schemas/vocabulary.py:27', 'labs/comlab/registry/integration_shim.py:79', 'labs/comlab/registry/schema_v2.py:11']`
  - After: `requires-python '>=3.11'; 3.11+ stdlib imports in shipped comlab/registry code: 3 e.g. ['labs/comlab/comlab/schemas/vocabulary.py:27', 'labs/comlab/registry/integration_shim.py:79', 'labs/comlab/registry/schema_v2.py:11']`
- Step 2 (`F-P5-7.py`):
  - Before:
    - `comlab: only in requirements.txt ['pytest', 'pytest-cov']; spec differs {}`
    - `dnalab: only in requirements.txt ['bandit', 'pyright', 'pytest', 'ruff']; spec differs {}`
    - `symptomlab: only in requirements.txt ['bandit', 'pyright', 'pytest', 'ruff']; spec differs {'pyyaml': ('pyyaml', 'pyyaml>=6.0')}`
    - `vinlab: only in requirements.txt ['bandit', 'mysql-connector-python', 'pyright', 'pytest', 'pyyaml', 'requests', 'ruff']; spec differs {}`
  - After:
    - `comlab: only in requirements.txt []; spec differs {}`
    - `dnalab: only in requirements.txt []; spec differs {}`
    - `symptomlab: only in requirements.txt []; spec differs {}`
    - `vinlab: only in requirements.txt ['mysql-connector-python', 'pyyaml', 'requests']; spec differs {}`
- Step 3 (COMLab pytest): `1091 passed, 5 skipped in 14.53s`
- Step 4 (VINLab pytest): `446 passed, 8 skipped in 11.15s`
- Success criterion 3 (`pip install --dry-run -r requirements.txt`):
  `Would install fourdapp-comlab-0.1.0 fourdapp-dnalab-1.0.0 fourdapp-dtclab-1.0.0 fourdapp-gaslab-1.0.0 fourdapp-obdlab-1.0.0 fourdapp-symptomlab-1.0.0 fourdapp-vinlab-1.0.0 fourdapp-wired-0.1.0 pyarrow-26.0.1`

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | `F-P5-5.py` prints `requires-python '>=3.11'`; `F-P5-7.py` lists no test/lint tool in any lab `requirements.txt` and `spec differs {}` for all four labs. |
| 2 | MET | COMLab pytest: `1091 passed, 5 skipped in 14.53s`; VINLab pytest: `446 passed, 8 skipped in 11.15s` (0 failed, 0 errors). |
| 3 | MET | `C:/4DApp/.venv/Scripts/python.exe -m pip install --dry-run -r requirements.txt` resolved: `Would install fourdapp-comlab-0.1.0 fourdapp-dnalab-1.0.0 fourdapp-dtclab-1.0.0 fourdapp-gaslab-1.0.0 fourdapp-obdlab-1.0.0 fourdapp-symptomlab-1.0.0 fourdapp-vinlab-1.0.0 fourdapp-wired-0.1.0 pyarrow-26.0.1` |
| 4 | MET | `git diff HEAD --stat` and `git status --porcelain` list only paths authorized by `### Files to touch ###`. |

## Decisions the task did not specify
- Kept `# Build-time` lines (`mysql-connector-python>=9.0`, `pyyaml>=6.0`, `requests>=2.31`) in `labs/vinlab/requirements.txt` because R2 specifically lists only the five test and lint tools (`pytest`, `pytest-cov`, `bandit`, `pyright`, `ruff`) to move to `requirements-dev.txt`, and Verification step 2 checks that no test tool is listed in a lab `requirements.txt`.
- Replaced the dev/test lines in `labs/dnalab/requirements.txt` with a single comment (`# Runtime: no third-party runtime dependencies (see pyproject.toml).`) so `labs/dnalab/requirements-dev.txt`'s `-r requirements.txt` continues to resolve cleanly.

## Pre-existing changes preserved
None (worktree started clean at `f4b8ee25`).

## Rollback
`git restore labs/comlab/pyproject.toml labs/comlab/requirements.txt labs/dnalab/requirements.txt labs/symptomlab/requirements.txt labs/vinlab/requirements.txt` and remove the six newly created files (`labs/{comlab,dnalab,symptomlab,vinlab}/requirements-dev.txt`, `apps/wired/audit_tasks/progress_notes/T-AUD-743.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-743.md`).

## Remaining risks or uncertainties
None.
