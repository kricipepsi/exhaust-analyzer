# Progress Note — T-AUD-693 (retire DTCLab Phase-2 scorer)

## Baseline (First action)

- `START_UTC`: `2026-12-18T23:42:14Z`
- Branch: `agy/T-AUD-693` (worktree lane expected)
- `BASE`: `508e0b41`
- `git status --porcelain`: clean (empty)
- `PYTHONPATH` import sanity (`$PWD/labs/dtclab`): `C:\4DApp\.agy\T-AUD-693\labs\dtclab\dtclab\__init__.py`
- `labs/dtclab/dtclab/__init__.py`: exports only `DataFusionSanitizer` (`__all__ = ["DataFusionSanitizer"]`); no deleted symbol exported.
- Preconditions: all 6 R1 files present (`checked`).
- R2 grep on `BASE` (`grep -rn "dtclab.ranking\|dtclab.family_map\|rank_candidates\|classify_top3\|ROUTING_TAG_TO_FAMILY\|families_for_tags" labs apps --include=*.py`, per-file match counts):
  ```text
  labs/dtclab/dtclab/family_map.py:5
  labs/dtclab/dtclab/ranking.py:16
  labs/dtclab/tests/unit/test_classify_top3.py:21
  labs/dtclab/tests/unit/test_family_map.py:18
  labs/dtclab/tests/unit/test_rank_candidates.py:37
  labs/dtclab/tests/unit/test_t_aud_675_d2_ranking_dna_gate.py:2
  labs/gaslab/gaslab/ranking.py:3
  labs/gaslab/tests/unit/test_classify_top3.py:14
  labs/gaslab/tests/unit/test_rank_candidates.py:8
  labs/gaslab/tests/unit/test_t_aud_673_d11_rank_step0.py:7
  labs/gaslab/tests/unit/test_t_aud_673_d12_rank_passes_dna.py:4
  labs/gaslab/tests/unit/test_t_aud_673_d13_timing_specific.py:5
  labs/gaslab/tests/unit/test_t_aud_673_d14_catch_all_last.py:3
  labs/gaslab/tests/unit/test_t_aud_930_rank_follows_classify.py:6
  labs/gaslab/tests/unit/test_t_aud_974_misfire_pair.py:3
  labs/gaslab/tests/unit/test_t_aud_982_egr_co_gate.py:2
  labs/gaslab/tests/unit/test_t_aud_983_rank_trim.py:6
  labs/gaslab/tests/unit/test_t_aud_988_gdi_carbon.py:3
  labs/gaslab/tests/unit/test_t_aud_989_ring_route.py:3
  labs/gaslab/tests/unit/test_t_aud_990_cam_maf_advanced_separation.py:2
  labs/gaslab/tests/unit/test_t_aud_991_ranking_trim_parity.py:3
  ```
  - All 15 hits outside the 6 R1 files are in `labs/gaslab/`, which defines and tests its own `gaslab.ranking.rank_candidates` and `gaslab.ranking.classify_top3`.
  - Settling check: `grep -rn "dtclab" labs/gaslab --include="*.py"` returns only `labs/gaslab/tests/unit/test_t_aud_722_kr2_import_isolation.py:15: "dtclab",` (an isolation test asserting gaslab does not import dtclab).
  - Narrowed check for `dtclab.ranking|dtclab.family_map|ROUTING_TAG_TO_FAMILY|families_for_tags` across `labs apps --include="*.py"` hits only the 6 R1 files in `labs/dtclab/`.
- Baseline Verification step 2 (`labs/dtclab` pytest): `618 passed in 6.64s`
- Baseline Verification step 3 (`labs/comlab` pytest): `1332 passed, 5 skipped in 11.69s` (restored `labs/comlab/registry/docs/case_library.html` via `git restore`)
- Baseline Verification step 4 (`apps/wired` pytest): `327 passed in 80.28s (0:01:20)`

## Readiness challenge

- (a) Starting state matches task: worktree branch `agy/T-AUD-693` at `508e0b41`, clean working tree, all 6 R1 files exist (`checked`), `labs/dtclab/dtclab/__init__.py` exports only `DataFusionSanitizer`, and baseline test counts match authoring (`labs/dtclab` `618 passed`, `labs/comlab` `1332 passed, 5 skipped`, `apps/wired` `327 passed`). The literal R2 grep also hits 15 unrelated `labs/gaslab/` files (soft finding recorded in `T-AUD-693.blocker.json`).
- (b) Test fails for intended reason: this is a code-removal row (R1–R3, no new tests); on `BASE`, the 6 R1 files are still present and account for 53 unit tests in `labs/dtclab` (`618 passed` instead of `565 passed`) and 99 grep hits in `labs/dtclab/`.
- (c) Independently derived decisive expected value compared with test: `pytest --collect-only -q` on the 4 R1 test files collected `53 tests`; `618 - 53 = 565`, matching Verification step 2's expected after-state `565 passed`. `labs/comlab` (`1332 passed, 5 skipped`) and `apps/wired` (`327 passed`) have zero imports of the deleted modules and must remain unchanged.
- (d) No contradiction or missing decision prevents implementation: the R2 grep's match on `labs/gaslab/` is an unqualified-token collision (`gaslab.ranking.{rank_candidates, classify_top3}`), not a caller of `dtclab`; triaged as SOFT (`T-AUD-693.blocker.json`, `stopped: false`) so implementation proceeds without data loss or rework.
- (e) Teach-back: remove DTCLab's unused Phase-2 scorer (`labs/dtclab/dtclab/ranking.py`, `labs/dtclab/dtclab/family_map.py`) and its four unit test files (`test_classify_top3.py`, `test_family_map.py`, `test_rank_candidates.py`, `test_t_aud_675_d2_ranking_dna_gate.py`) via `git rm`, making no other code edits. The decisive check is that zero references to `dtclab.ranking`, `dtclab.family_map`, `ROUTING_TAG_TO_FAMILY`, or `families_for_tags` remain in `labs/` or `apps/`, `labs/dtclab` reports `565 passed` (0 failed/error), `labs/comlab` reports `1332 passed, 5 skipped`, and `apps/wired` reports `327 passed`.

## Assumptions worked past

1. **R2 grep hits `labs/gaslab/` (SOFT finding in `T-AUD-693.blocker.json`).** Because `labs/gaslab/gaslab/ranking.py` and 14 gaslab unit tests define/call GasLab's own `rank_candidates` and `classify_top3` with zero `dtclab` imports, the literal R2 grep matches 15 `labs/gaslab/` files both before and after deletion. We report both the literal R2 grep output (showing only those 15 `labs/gaslab/` files remain) and the `dtclab`-scoped grep (showing 0 matches after deletion).
2. **Worktree lane rules (`T-AUD-693.go.txt`).** No `git commit`, `git push`, `git switch`, or `git checkout`; `git rm` without commit is used for the 6 deleted files, `git restore` is used to restore `labs/comlab/registry/docs/case_library.html` after comlab pytest, and the RESULT omits the git branch/log paste.

## VERIFICATION GATE

- Verdict: **CLEAN-WITH-FINDINGS** (soft spec finding recorded in `apps/wired/audit_tasks/progress_notes/T-AUD-693.blocker.json`, validated `OK`: literal R2 grep matches 15 unrelated `labs/gaslab/` files; zero `dtclab` references remain).
- Step 1 (R2 grep after `git rm`):
  - Literal grep (`grep -rl "dtclab.ranking\|dtclab.family_map\|rank_candidates\|classify_top3\|ROUTING_TAG_TO_FAMILY\|families_for_tags" labs apps --include="*.py"`): lists only the 15 unrelated `labs/gaslab/` files (`gaslab.ranking.rank_candidates` / `classify_top3`); zero hits in `labs/dtclab/` or `apps/`.
  - R2 grep excluding `labs/gaslab` (`--exclude-dir="gaslab"`): no output (`EXIT=1`).
  - `dtclab`-specific grep (`dtclab\.ranking\|dtclab\.family_map\|ROUTING_TAG_TO_FAMILY\|families_for_tags` across `labs apps --include="*.py"`): no output (`EXIT=1`).
- Step 2 (`labs/dtclab` pytest with `PYTHONPATH=$PWD/labs/dtclab`): `565 passed in 4.82s` (base `618 passed` minus 53 deleted tests, 0 failed, 0 errors).
- Step 3 (`labs/comlab` pytest with `PYTHONPATH=$PWD/labs/comlab;$PWD/labs/dtclab` + `git restore -- labs/comlab/registry/docs/case_library.html`): `1332 passed, 5 skipped in 10.31s` (matches base, 0 failed, 0 errors).
- Step 4 (`apps/wired` pytest with worktree `PYTHONPATH`): `327 passed in 81.66s (0:01:21)` (matches base, 0 failed, 0 errors).
- Step 5 (`git status --porcelain`): only the 6 staged `git rm` deletions and the 3 untracked task artefact files (`T-AUD-693.md`, `T-AUD-693.blocker.json`, `RESULT_T-AUD-693.md`); Cowork commits on promotion per lane rules.

## CODE REVIEW

- **Axis 1 — Scope (BLOCKING): PASS.** Only the 6 R1 files were deleted via `git rm`; no other `.py` file was modified (`dtclab/__init__.py` had no export of any deleted name); all out-of-scope items (DTCLab docs T-AUD-1025, Cowork audit probes, COMLab ranking) were left untouched.
- **Axis 2 — Contracts (BLOCKING): PASS.** No payload fields or interfaces added or altered; `dtclab/__init__.py` public surface (`DataFusionSanitizer`) is unchanged.
- **Axis 3 — Provenance (BLOCKING): PASS.** No new code or numeric literals added (pure code removal per R3).
- **Axis 4 — Boundaries (BLOCKING): PASS.** No cross-lab imports introduced; lab isolation preserved.
- **Axis 5 — Tests: PASS.** All three suites (`labs/dtclab` 565 passed, `labs/comlab` 1332 passed / 5 skipped, `apps/wired` 327 passed) ran cleanly with `PYTHONDONTWRITEBYTECODE=1` and `-p no:cacheprovider`.
- **Axis 6 — Structural craft (WARNING): PASS.** Clean `git rm` deletion with zero residual dead imports or exports.

## Time

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-18T23:42:14Z | 2026-12-18T23:46:57Z | 4.7 | ABSENT |
