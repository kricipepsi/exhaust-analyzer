# T-AUD-722 — GASLab KR2 import isolation and HLD KR trace

## Readiness challenge
- (a) Starting state matches task: `git status --porcelain` is clean, branch is `agy/T-AUD-722` (worktree lane expected), `BASE` is `19ad7f47`, all three precondition files exist (`PRD_GASLab.md` line 59 defines KR2, `HLD_GASLab.md`, `F-D2-25.py`), and baseline `F-D2-25.py` reports 0 KR hits, `gaslab isolation tests: []`, and `RESULT: defect reproduces: no 95 % assertion, no isolation test, no KR traced past the PRD`.
- (b) Test fails for intended reason: per R3, no violation exists in `labs/gaslab/gaslab/` today; the defect is that nothing enforces KR2 and HLD has no KR trace lines (`F-D2-25.py` reproduces this). The new test's negative case (`import comlab`) proves the AST detector catches a cross-lab import.
- (c) Independently derived decisive expected value compared with test: `labs/gaslab/gaslab/` has 12 `.py` files with zero imports of `{"comlab", "dtclab", "obdlab", "vinlab", "dnalab", "symptomlab", "wired", "ui"}`, while parsing `"import comlab"` must yield a violation for `comlab`; adding one KR1 line and one KR2 line to `HLD_GASLab.md` makes `F-D2-25.py` report `KR1 hits: 1`, `KR2 hits: 1`, the new test path in `gaslab isolation tests`, and `RESULT: defect changed: re-read`.
- (d) No contradiction or missing decision prevents implementation.
- (e) Teach-back: We add an AST-based import-isolation unit test for `labs/gaslab/gaslab/` (with an inline `import comlab` negative check) and add two KR trace lines (KR1 un-enforced via T-AUD-758, KR2 enforced by the new test) to `labs/gaslab/docs/HLD_GASLab.md`. The decisive checks are `F-D2-25.py` reporting `KR2 hits >= 1`, the new test in `gaslab isolation tests`, and `RESULT: defect changed: re-read`, plus the full `labs/gaslab` pytest suite passing.

## Assumptions worked past
- Placed the two KR trace lines directly below the table in `labs/gaslab/docs/HLD_GASLab.md` §8 (Non-Functional Requirements), since §8 lists boundary coverage and import isolation targets and `### Files to touch ###` restricts edits to the KR trace lines only.

## Baseline (`First action`, `BASE = 19ad7f47`)
```text
KR1 hits in HLD/DLD/LLD/BDD: 0
KR2 hits in HLD/DLD/LLD/BDD: 0
KR3 hits in HLD/DLD/LLD/BDD: 0
KR4 hits in HLD/DLD/LLD/BDD: 0
gaslab isolation tests: []
labs/gaslab/tests/generative/test_fuzz.py: absent
labs/gaslab/tests/generative/test_boundary.py:18: assert len(report.cases) == 1020, f"Expected 1020 cases, got {len(report.cases)}"
labs/gaslab/tests/generative/test_boundary.py:19: assert len(report.verdicts) == 1020
labs/gaslab/tests/generative/test_boundary.py:23: assert v["actual"], f"{v['case_id']}: empty actual — entry_point likely crashed"
RESULT: defect reproduces: no 95 % assertion, no isolation test, no KR traced past the PRD
```

## Design notes
- New file: `labs/gaslab/tests/unit/test_t_aud_722_kr2_import_isolation.py`
  - `FORBIDDEN_PACKAGES: frozenset[str] = frozenset({"comlab", "dtclab", "obdlab", "vinlab", "dnalab", "symptomlab", "wired", "ui"})`
  - `find_forbidden_imports(source: str, label: str = "<string>") -> list[str]`: parses `source` with `ast.parse`, walks `ast.Import` and absolute `ast.ImportFrom` (`node.level == 0 and node.module is not None`), extracts the top-level package `mod.split(".")[0]`, and returns formatted violation strings when in `FORBIDDEN_PACKAGES`.
  - `test_gaslab_package_has_no_cross_lab_or_app_imports() -> None`: locates `labs/gaslab/gaslab/` relative to `__file__`, asserts `.py` files are found, runs `find_forbidden_imports` on every `.py` file, asserts zero violations.
  - `test_detector_catches_forbidden_import() -> None`: verifies `find_forbidden_imports("import comlab")` returns a non-empty list naming `comlab` (plus `from obdlab.contracts import X` for `ImportFrom` coverage).
- Approach chosen: pure `ast` inspection matching `audit/tools/isolation.py` semantics, without importing foreign packages. Approach rejected: regex line matching (misses multi-line imports or hits comments/strings).

## VERIFICATION GATE
Verdict: `CLEAN`

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | `py_compile`, `ruff check`, `ruff check --select S` | PASS (note: S101 only) | `py_compile=0`, `ruff check` `All checks passed!` (`0`), `ruff check --select S` flagged only standard pytest `assert` (`S101`, 6 occurrences in test functions; 0 non-assert security findings) |
| 2 | `pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` | PASS | `0 errors, 0 warnings, 0 informations` on `labs/gaslab/tests/unit/test_t_aud_722_kr2_import_isolation.py` |
| 3 | Verification Step 1 (`F-D2-25.py`) | PASS | `KR1 hits in HLD/DLD/LLD/BDD: 1`, `KR2 hits in HLD/DLD/LLD/BDD: 1`, `gaslab isolation tests: ['labs/gaslab/tests/unit/test_t_aud_722_kr2_import_isolation.py']`, `RESULT: defect changed: re-read` |
| 4 | Verification Step 2 (`labs/gaslab` pytest) | PASS | `321 passed, 1 skipped, 4 deselected in 12.29s` (0 failed, 0 errors; includes 2 new tests in `test_t_aud_722_kr2_import_isolation.py`) |
| 5 | Verification Step 3 (`git diff HEAD --stat` + `git status --porcelain`) | PASS | Only the 4 authorised paths in `### Files to touch ###` modified/created; no unrelated changes or cache files |

## CODE REVIEW
Verdict: `CLEAN`

1. **Scope (BLOCKING):** PASS — Every changed line traces to R1/R2 and `### Files to touch ###`: new unit test `labs/gaslab/tests/unit/test_t_aud_722_kr2_import_isolation.py` and the two KR trace lines in `labs/gaslab/docs/HLD_GASLab.md` (frontmatter preserved). Out-of-scope items (KR1 assertion, `BDD_GASLab.md`, claim registers, probes) untouched.
2. **Contracts (BLOCKING):** PASS — No payload schema or COMLab mapping changed.
3. **Provenance (BLOCKING):** PASS — No numeric threshold literals introduced in production code; test cites `PRD_GASLab.md:59`.
4. **Boundaries (BLOCKING):** PASS — Test inspects `labs/gaslab/gaslab/` via `ast` without importing any other lab or app package; inline negative test cases are string literals.
5. **Tests:** PASS — Pure unit tests, no network, no live app, asserts non-empty file population (`assert py_files`), negative case proves detector catches both `import comlab` and `from obdlab.contracts import Foo`.
6. **Structural craft (WARNING):** Clean; matches sibling `test_t_aud_*.py` conventions (`from __future__ import annotations`, module docstring, concise helpers).

## Time
| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-14T08:19:35Z | 2026-12-14T08:21:03Z | 1.5 | ABSENT |
