# T-AUD-755 — ui v7 tests in gate

## Readiness challenge
(a) starting state matches task: branch `agy/T-AUD-755` (expected per `.go.txt` lane rule), `BASE` `0af4a30d`, `git status --porcelain` clean, and all preconditions (`audit/tools/baseline.sh`, `apps/wired/pyproject.toml`, `audit/recheck_20261213/probes_P1-P5/F-P2-1.py`) exist (`checked`).
(b) test fails for intended reason: `audit/recheck_20261213/probes_P1-P5/F-P2-1.py` prints `apps/ui/tests: 26 test files; collected by baseline: False` and `apps/wired/v7/tests: 12 test files; collected by baseline: False` because `apps/ui` is not in `PKGS` in `audit/tools/baseline.sh` and `v7/tests` is not in `testpaths` in `apps/wired/pyproject.toml`.
(c) independently derived decisive expected value compared with test: `F-P2-1.py` reads `PKGS="..."` from `audit/tools/baseline.sh` and `[tool.pytest.ini_options].testpaths` from each package's `pyproject.toml` (defaulting to `["."]` when absent, which covers `apps/ui/tests`). Adding `apps/ui` to `PKGS` and setting `testpaths = ["tests", "v7/tests"]` in `apps/wired/pyproject.toml` makes both `apps/ui/tests` and `apps/wired/v7/tests` match `collected by baseline: True`, and increases `apps/wired` pytest collection from 212 to 273+ (212 + 61).
(d) no contradiction or missing decision prevents implementation: R1, R2, R3, and `### Files to touch ###` fully specify the two edits (`PKGS` and the pytest line in `audit/tools/baseline.sh`; `testpaths` in `apps/wired/pyproject.toml`).
(e) teach-back: Add `apps/ui` to `PKGS` and run the pytest loop with `PYTHONUTF8=1` in `audit/tools/baseline.sh`, and set `testpaths = ["tests", "v7/tests"]` in `apps/wired/pyproject.toml`. Decisive checks are `F-P2-1.py` printing `collected by baseline: True` for both `apps/ui/tests` and `apps/wired/v7/tests`, `apps/wired` pytest printing `273 passed` or more, and `apps/ui` pytest passing.

## Assumptions worked past
- Lane rule: working branch is `agy/T-AUD-755` (not `audit-T-AUD-fixes-20261211`); no `git commit`, `git push`, `git switch`, or `git checkout` will be run; diff check uses `git diff HEAD` plus `git status --porcelain`.
- `audit/tools/baseline.sh` line 13 (`python audit/tools/erosion.py $PKGS apps/ui`) is left untouched because `### Files to touch ###` authorizes modifying only `PKGS` and the pytest line; noted as a follow-up wish in the RESULT.

## Baseline
`BASE`: `0af4a30d` (branch `agy/T-AUD-755`, clean working tree)

Verification step 1 on base:
```
apps/ui/tests: 26 test files; collected by baseline: False
apps/wired/v7/tests: 12 test files; collected by baseline: False
```

## VERIFICATION GATE
- Step 1 (`C:/4DApp/.venv/Scripts/python.exe -X utf8 -B audit/recheck_20261213/probes_P1-P5/F-P2-1.py` filtered for `apps/(ui|wired/v7)/tests`): PASS (exit 0):
  - `apps/ui/tests: 26 test files; collected by baseline: True`
  - `apps/wired/v7/tests: 12 test files; collected by baseline: True`
- Step 2 (`apps/wired` pytest with `PYTHONDONTWRITEBYTECODE=1`, `-p no:cacheprovider -q`): PASS (exit 0) — `283 passed in 37.40s` (>= `273 passed`, 0 failed, 0 errors).
- Step 3 (`apps/ui` pytest with `PYTHONDONTWRITEBYTECODE=1 PYTHONUTF8=1`, `-p no:cacheprovider -q`): PASS (exit 0) — `144 passed in 15.93s` (0 failed, 0 errors).
- Step 4 (`git diff HEAD --stat` and `git status --porcelain`): PASS — only `audit/tools/baseline.sh`, `apps/wired/pyproject.toml`, `apps/wired/audit_tasks/progress_notes/T-AUD-755.md`, and `apps/wired/audit_tasks/results/RESULT_T-AUD-755.md` touched.

## CODE REVIEW
- Scope (BLOCKING): PASS — `audit/tools/baseline.sh` modifies only `PKGS` (added `apps/ui`) and the pytest loop line (added `PYTHONUTF8=1`); `apps/wired/pyproject.toml` modifies only `testpaths = ["tests", "v7/tests"]`. No out-of-scope edits (`registry/tests`, dependency names, probes, or registers untouched).
- Contracts / Provenance / Boundaries: N/A (shell script and `pyproject.toml` config edits only; no Python source or payload changes).
- Tests: PASS — no new test added (per R3); `F-P2-1.py` flips both lines from `False` to `True`, `apps/wired` runs 283 passing tests (including `v7/tests`), and `apps/ui` runs 144 passing tests.
- Verdict: CLEAN.

## Time
| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement+verify | 2026-12-14T10:02:06Z | 2026-12-14T10:04:09Z | 2.05 | ABSENT |
