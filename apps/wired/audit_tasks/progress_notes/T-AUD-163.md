# T-AUD-163 progress note: retire dead v1 router members

## Baseline (read-only, before any edit)
- `git branch --show-current` → `fix/T-AUD-163`; `git status --porcelain` → empty; router `wc -l` → `2187`. HEAD `4489b35f`.
- Preconditions loop → `checked`, no `MISSING`.
- Step 1 → 21 `defined …` lines, `DEAD 21` (P1).
- Step 2 → `510 passed in 9.50s` / `193 passed in 8.28s` / `79 passed in 5.24s` (P2).
- `pytest --collect-only` over the three R2 files + `TestOperatorEvaluator` + the two `generate_remediation` tests →
  `44 tests collected`.

## Readiness
- (a) Starting state matches: branch, clean tree, 2187 lines, P1 and P2 all printed as pinned.
- (b) Step 1 fails for the intended reason: `DEAD 21`, one line per R1 name, at the lines the AST locates.
- (c) Independent expected value: 510 − 44 collected cases = 466, equal to P3 comlab; wired and UI do not import the
  deleted names (grep over `labs apps --include=*.py` finds only comments/docstrings outside the router), so 193/79 hold.
- (d) No contradiction prevents implementation. Soft ambiguities below, recorded and worked past.
- (e) Teach-back: delete the 21 R1 definitions from the router, the 44 v1-only test cases (3 files + the class and 2
  tests), and the imports ruff then flags F401. Decisive checks: step 1 prints `DEAD 0` and the comlab suite prints
  `466 passed` with wired 193 and UI 79 unchanged, and the corpus delta shows `changed 0 of 314`.

## Assumptions worked past
- R1 says "Change no other line". The section banner comments that head only deleted members (router "PID resolver"
  banner and its two comment lines above `_PID_SOURCES`; class banners "§4.2 step 6", "§4.2 steps 2 + 3 + 4",
  "§4.2 step 5 + scoring", "Remediation lookup") are not definitions, so they stay. Reviewer can delete them in one
  follow-up hunk; no data loss.
- R2 names "the comment header line" `# evaluate_operator — §4.2 step 6`. That header is a 3-line banner (`# ===` rule,
  title, `# ===` rule). I delete the whole 3-line block, so no orphan rule lines remain.
- Blank lines: for each deleted definition I delete its lines (decorator to `end_lineno`) and the blank lines that
  follow it, so the kept neighbours keep their original spacing.

## Work
- R1: AST ranges (decorator to `end_lineno`, plus the blank lines that follow) for the 21 names; 1377 lines dropped;
  router 2187 → 810 lines before R3. All 21 names found (script asserted the set).
- R2: `git rm` of the three files; in `test_fault_atlas_router.py` deleted lines 265-369 (the two
  `test_generate_remediation_*` tests, the 3-line `evaluate_operator — §4.2 step 6` banner, `class TestOperatorEvaluator`
  and its trailing blanks) and docstring lines 5-6. No helper or import became unused (ruff F401 clean on the file).
- R3: `ruff check --select F401 --fix` on the router only. It removed `dataclass`, `Literal`, `CompensatedRichResult`,
  and the vocabulary names `AirMeteringStrategy`, `DTCRoutingTag`, `FuelSystemStatus`, `Horizon`, `Mode06MonitorState`,
  `O2FailureMode`. `VEValidity` stays (`_VE_TARGETS`).
- Commit: the first `git add` failed (the three deleted paths were already staged by `git rm`, so the pathspec did not
  match), and the first commit held only the deletions. I staged the two modified files and amended that unpushed
  task-branch commit. Final: `471180d1`, 5 files, 1 insertion, 1658 deletions.

## VERIFICATION GATE
| step | command | output | expected | verdict |
|---|---|---|---|---|
| 1 | `dead_check.py` on router | `DEAD 0` | `DEAD 0` (was P1 `DEAD 21`) | PASS |
| 2 | comlab / wired / ui suites | `466 passed in 8.80s` / `193 passed in 8.24s` / `79 passed in 5.24s` | P3 | PASS |
| 3 | `.venv-loop` ruff on router + test file | `All checks passed!` | same | PASS |
| 4 | `verdicts.py` → `after.json`; `corpus_delta.py` | `changed 0 of 314` / `family accuracy 223 of 314 (before 223)` / `gained 0 lost 0` | P4 | PASS |
| 5 | `git diff -U0 HEAD~1 HEAD -- router \| grep -c "^+[^+]"` | `1` (`+from typing import Any, TypedDict, cast`) | `1` | PASS |
| 5 | `git status --porcelain` | only the note (RESULT added after) | note + RESULT | PASS |
Extra (skill task-end gate): `py_compile` router OK; `ruff --select S`: router 0, test file 37 × S101 (HEAD: 64 × S101);
pyright: router 0 errors (HEAD: 3, all inside deleted `execute_triage_loop`), test file 6 errors `No parameter named
"maf_status"/"map_status"`, present at HEAD (lines 147/148/547/548/584/585); deployed-layout import `from wired import
diagnose` → `import ok`. Baseline `audit/tools/baseline.sh` and `isolation.py`: NOT RUN (the task names step 2 as the
only repo-wide gate).

## CODE REVIEW
- Scope: every changed line is an R1/R2/R3 deletion, plus the one R3 rewrite of the `typing` import. No out-of-scope
  file touched. `enable_*`, module constants, `self.registry`, `_remediation_map`, `_load_registry`,
  `test_registry_remediation_map_loaded` untouched (T-AUD-167 / T-AUD-149).
- Kept by rule: `_resolve_output_fault_family`, `build_differential_siblings`, `TriageVerdict`.
- Finding (WARNING, by rule): five orphan section banners stay in the router (see Assumptions). Four stack directly
  above `apply_catalyst_damage_override`; "Remediation lookup" sits above the `route` banner; the "PID resolver" banner
  and its two comment lines sit above the `FaultAtlasRouter` banner.
- Finding (out of scope): comments outside the router still name `execute_triage_loop` / `_PID_SOURCES` /
  `_resolve_pid` (`comlab/schemas/ingestion.py`, `comlab/analytics/delta_engine.py`, `registry/integration_shim.py:344`,
  `apps/wired/wired/composition.py`); `TriageVerdict` docstring says "from execute_triage_loop". No code calls them.
- Verdict: CLEAN.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + readiness | 2026-12-07T00:50:03Z | 2026-12-07T00:51:45Z | 1.7 (102 s) | ABSENT |
| edit + verify + commit | 2026-12-07T00:51:45Z | 2026-12-07T00:54:08Z | 2.4 (143 s) | ABSENT |
| note + RESULT | 2026-12-07T00:54:08Z | 2026-12-07T00:54:52Z | 0.7 (44 s) | ABSENT |
| total | 2026-12-07T00:50:03Z | 2026-12-07T00:54:52Z | 4.8 (289 s) | ABSENT (no context meter is visible in session) |
Stop rule 40 min: not reached.
