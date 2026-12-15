# Progress Note — T-AUD-743 (lab manifests)

## Readiness challenge
- (a) Starting state matches task: `git status --porcelain` is clean, branch is `agy/T-AUD-743` (expected worktree branch per lane rules), `BASE` is `f4b8ee25`, P0 confirmed (`labs/comlab/pyproject.toml:10` has `requires-python = ">=3.10"`), all preconditions exist, and neither `requirements.txt` nor `render.yaml` reads any lab `requirements.txt` (R3 clear).
- (b) Test fails for intended reason: baseline `F-P5-5.py` reports `requires-python '>=3.10'` alongside 3 shipped 3.11+ stdlib imports; baseline `F-P5-7.py` reports test/lint tools (`pytest`, `pytest-cov`, `bandit`, `pyright`, `ruff`) in all four lab `requirements.txt` files and `pyyaml` spec drift (`'pyyaml'` vs `'pyyaml>=6.0'`) in `symptomlab`.
- (c) Independently derived decisive expected value compared with test: only `labs/comlab/pyproject.toml` has `requires-python` below 3.11 (all other `labs/*/pyproject.toml` and `apps/*/pyproject.toml` are `>=3.11`, `>=3.12`, or `>=3.14`), so updating it makes `F-P5-5.py` report `requires-python '>=3.11'`; moving the five test/lint tools to sibling `requirements-dev.txt` files and setting `symptomlab/requirements.txt` to `pyyaml` leaves zero test/lint tools in any lab `requirements.txt` and `spec differs {}` across all four labs in `F-P5-7.py`.
- (d) No contradiction or missing decision prevents implementation: R1-R4, `### Files to touch ###`, and `### Verification ###` are consistent; R3 hand-back condition is not triggered.
- (e) Teach-back: Update `labs/comlab/pyproject.toml` to `requires-python = ">=3.11"`, move test/lint dependencies out of the four lab `requirements.txt` files into sibling `requirements-dev.txt` files starting with `-r requirements.txt`, and align `symptomlab/requirements.txt` to `pyyaml` matching its `pyproject.toml`. The decisive check is that `F-P5-5.py` prints `requires-python '>=3.11'`, `F-P5-7.py` shows no test/lint tools in any lab `requirements.txt` and empty `spec differs {}`, the comlab and vinlab pytest suites pass, and `pip install --dry-run -r requirements.txt` resolves.

## Assumptions worked past
- `labs/vinlab/requirements.txt` keeps its `# Build-time` lines (`mysql-connector-python>=9.0`, `pyyaml>=6.0`, `requests>=2.31`) because R2 explicitly names only the five test and lint tools (`pytest`, `pytest-cov`, `bandit`, `pyright`, `ruff`) to move to `requirements-dev.txt`, and Verification step 2 expects "no test tool listed in a lab requirements.txt; no spec difference".
- `labs/dnalab/requirements.txt` retains a comment noting there are no third-party runtime dependencies (its `pyproject.toml` lists only first-party `fourdapp-symptomlab` and `fourdapp-vinlab`) so `-r requirements.txt` in `labs/dnalab/requirements-dev.txt` remains valid.
- Lane rules override git commit/checkout/branch-name checks: working on `agy/T-AUD-743` without running `git commit`/`git checkout`; Verification step 5 uses `git diff HEAD` and `git status --porcelain`.

## Baseline (before edits)
- Start UTC: `2026-12-13T22:59:25Z`
- `BASE`: `f4b8ee25`
- `F-P5-5.py`:
  ```
  requires-python '>=3.10'; 3.11+ stdlib imports in shipped comlab/registry code: 3 e.g. ['labs/comlab/comlab/schemas/vocabulary.py:27', 'labs/comlab/registry/integration_shim.py:79', 'labs/comlab/registry/schema_v2.py:11']
  ```
- `F-P5-7.py`:
  ```
  comlab: only in requirements.txt ['pytest', 'pytest-cov']; spec differs {}
  dnalab: only in requirements.txt ['bandit', 'pyright', 'pytest', 'ruff']; spec differs {}
  symptomlab: only in requirements.txt ['bandit', 'pyright', 'pytest', 'ruff']; spec differs {'pyyaml': ('pyyaml', 'pyyaml>=6.0')}
  vinlab: only in requirements.txt ['bandit', 'mysql-connector-python', 'pyright', 'pytest', 'pyyaml', 'requests', 'ruff']; spec differs {}
  ```

## VERIFICATION GATE
Verdict: `CLEAN`

1. Probe `F-P5-5.py`:
   - Command: `$env:PYTHONUTF8='1'; C:/4DApp/.venv/Scripts/python.exe -X utf8 -B audit/recheck_20261213/probes_P1-P5/F-P5-5.py`
   - Output: `requires-python '>=3.11'; 3.11+ stdlib imports in shipped comlab/registry code: 3 e.g. ['labs/comlab/comlab/schemas/vocabulary.py:27', 'labs/comlab/registry/integration_shim.py:79', 'labs/comlab/registry/schema_v2.py:11']`
   - Result: PASS (`requires-python '>=3.11'`; previous `'>=3.10'` absent).
2. Probe `F-P5-7.py`:
   - Command: `$env:PYTHONUTF8='1'; C:/4DApp/.venv/Scripts/python.exe -X utf8 -B audit/recheck_20261213/probes_P1-P5/F-P5-7.py`
   - Output:
     ```
     comlab: only in requirements.txt []; spec differs {}
     dnalab: only in requirements.txt []; spec differs {}
     symptomlab: only in requirements.txt []; spec differs {}
     vinlab: only in requirements.txt ['mysql-connector-python', 'pyyaml', 'requests']; spec differs {}
     ```
   - Result: PASS (no test/lint tool in any lab `requirements.txt`; no spec difference; previous `pytest`, `pytest-cov`, `bandit`, `pyright`, `ruff` entries and `symptomlab` `pyyaml` spec drift absent).
3. COMLab pytest suite:
   - Command: `$env:PYTHONDONTWRITEBYTECODE='1'; $env:PYTHONPATH='C:\4DApp\.agy\T-AUD-743\labs\comlab'; cd labs/comlab; C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q registry tests` (followed by `git restore labs/comlab/registry/docs/case_library.html`)
   - Output: `1091 passed, 5 skipped in 14.53s`
   - Result: PASS (0 failed, 0 errors).
4. VINLab pytest suite:
   - Command: `$env:PYTHONDONTWRITEBYTECODE='1'; $env:PYTHONPATH='C:\4DApp\.agy\T-AUD-743\labs\vinlab'; cd labs/vinlab; C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q`
   - Output: `446 passed, 8 skipped in 11.15s`
   - Result: PASS (0 failed, 0 errors).
5. Root requirements dry-run (Success criterion 3):
   - Command: `C:/4DApp/.venv/Scripts/python.exe -m pip install --dry-run -r requirements.txt`
   - Last resolution line: `Would install fourdapp-comlab-0.1.0 fourdapp-dnalab-1.0.0 fourdapp-dtclab-1.0.0 fourdapp-gaslab-1.0.0 fourdapp-obdlab-1.0.0 fourdapp-symptomlab-1.0.0 fourdapp-vinlab-1.0.0 fourdapp-wired-0.1.0 pyarrow-26.0.1`
   - Result: PASS (resolved cleanly; only pip upgrade notice emitted on stderr).
6. Scope check (Success criterion 4 / Step 5):
   - Verified via `git diff HEAD --stat` and `git status --porcelain`: only paths authorized by `### Files to touch ###` are modified or created.

## CODE REVIEW
- Axis 1 (Scope — BLOCKING): PASS. Only `labs/comlab/pyproject.toml` (line 10 `requires-python`), the four lab `requirements.txt` files, the four new sibling `requirements-dev.txt` files, this progress note, and the RESULT file were touched. Root `requirements.txt`, `constraints.txt`, `render.yaml`, probes, and ledgers are untouched.
- Axis 2 (Contracts — BLOCKING): N/A (no payload schema or composition fields changed).
- Axis 3 (Provenance — BLOCKING): N/A (no domain numeric thresholds changed; `>=3.11` is mandated by R1 for 3.11 stdlib `StrEnum`/`tomllib`).
- Axis 4 (Boundaries — BLOCKING): PASS. No cross-lab Python imports added; no `.py` files modified.
- Axis 5 (Tests): PASS. Both acceptance probes (`F-P5-5.py`, `F-P5-7.py`) and both lab suites (`comlab`, `vinlab`) ran and passed.
- Axis 6 (Structural craft — WARNING): Clean. Every `requirements-dev.txt` starts with `-r requirements.txt` and preserves the original dev/test version specifiers.

## Time
| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-13T22:59:25Z | 2026-12-13T23:01:18Z | 1.9 | ABSENT |
