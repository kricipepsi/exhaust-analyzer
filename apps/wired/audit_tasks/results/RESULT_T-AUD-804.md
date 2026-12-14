# Result

## Status
completed

## Summary
Replaced the triangle-sum-16 split inside the GASLab collision rule (`labs/gaslab/gaslab/rule_engine.py::_definitive_match`, `labs/gaslab/gaslab/data/gas_lab_ontology.yaml`, and `labs/gaslab/docs/DLD_GASLab.md`) with the R2 ordered split: (a) `co + co2 < 15.0` and `hc <= 100` → `EXHAUST_AIR_LEAK`, (b) `lambda_chem(reading) < 1.0` and `co > 1.0` → `RICH_MISFIRE`, (c) fall-through to subsequent rules when neither arm holds, preserving the triangle gate's `sample_validity` (T-GASA-2). Updated all 13 P2 PIN tests per R3 (keeping all plan choices 1–6 per C4) and added 7 unit tests in `test_t_aud_673_d2_collision_rich_gate.py` covering R4(a)–(d) and C1(e)–(g) with verified red gate and mutant killing.

### Time
| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| plan | `2026-12-14T18:04:19Z` | `2026-12-14T18:07:53Z` | `3.6` | `ABSENT` |
| implement | `2026-12-14T18:14:08Z` | `2026-12-14T18:18:56Z` | `4.8` | `ABSENT` |

## Files changed
Modified (9):
- `labs/gaslab/gaslab/rule_engine.py` (collision block in `_definitive_match` only)
- `labs/gaslab/gaslab/data/gas_lab_ontology.yaml` (`reasoning_grammar.collision_rule` only)
- `labs/gaslab/docs/DLD_GASLab.md` (line 272 `collision_rule:` only)
- `labs/gaslab/tests/unit/test_rule_engine.py` (`test_collision_still_fires_when_hc_low` and `test_collision_tier_max_scales_with_catalyst` only)
- `labs/gaslab/tests/unit/test_t_aud_740_mutants.py` (`test_f_p4_4_collision_triangle_arm_returns_rich_misfire_with_low_hc` → `test_f_p4_4_collision_leak_arm_returns_exhaust_air_leak_with_low_hc` only)
- `labs/gaslab/tests/unit/test_t_gasa_18_co_normal_max.py` (`test_collision_fires_above_co_0_3_with_cat` only)
- `labs/gaslab/tests/unit/test_t_gasa_2_collision_validity.py` (`test_collision_inside_the_valid_band_stays_valid` only)
- `labs/gaslab/tests/unit/test_t_p8_7_hc_discriminator.py` (3 P2 tests only)
- `labs/gaslab/tests/unit/test_validators.py` (`RICH_MISFIRE` sub-case of `test_masking_rule_overrides_all_lean_misfires` only)

Created (3):
- `labs/gaslab/tests/unit/test_t_aud_673_d2_collision_rich_gate.py`
- `apps/wired/audit_tasks/progress_notes/T-AUD-804.md`
- `apps/wired/audit_tasks/results/RESULT_T-AUD-804.md`

## Commands executed
All commands ran inside worktree `C:\4DApp\.agy\T-AUD-804` with `PY=C:/4DApp/.venv/Scripts/python.exe`, `PYTHONDONTWRITEBYTECODE=1`, and (for pytest runs) `PYTHONPATH=C:\4DApp\.agy\T-AUD-804\labs\gaslab;C:\4DApp\.agy\T-AUD-804\apps\ui;C:\4DApp\.agy\T-AUD-804\apps\wired`:
1. Red gate (pre-fix, C2): `(cd labs/gaslab) $PY -m pytest -p no:cacheprovider -q -rA tests/unit/test_t_aud_673_d2_collision_rich_gate.py`
2. Static checks: `$PY -m py_compile <8 .py files>`, `py -m ruff check <8 .py files>`, `py -m ruff check --select S labs/gaslab/gaslab/rule_engine.py`, `py -m ruff check --select S --ignore S101 <7 test files>`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe <8 .py files>`
3. Anti-orphan check (`Select-String` over `labs/` and `apps/` for `leak_co_co2_max`, `rich_lambda_max`, `rich_co_min`, `triangle_sum_threshold`) and in-memory mutant matrix for all 7 R4/C1 mutants
4. Verification step 1: `$PY -I -B audit/logic_20261213/probes/T-AUD-673/D2.py`
5. Verification step 2: `(cd labs/gaslab) $PY -m pytest -p no:cacheprovider -q tests/unit/test_t_aud_673_d2_collision_rich_gate.py`
6. Verification step 3: `(cd labs/gaslab) $PY -m pytest -p no:cacheprovider -q`
7. Verification step 4: `(cd apps/wired) $PY -m pytest -p no:cacheprovider -q`
8. Verification step 5: `(cd apps/ui) $PY -m pytest -p no:cacheprovider -q`
9. Verification step 6 (C3): `git status --porcelain` and `git diff 265c4033 --stat`

## Validation evidence
- **Red gate (pre-fix on `265c4033`, C2):** `6 failed, 1 passed in 0.49s` — `(a)` failed with `RICH_MISFIRE`, `(b)` failed with `(RICH_MISFIRE, VALID)`, `(d)` failed with `RICH_MISFIRE`, `(e)` failed with `EXHAUST_AIR_LEAK`, `(f)` failed with `RICH_MISFIRE`, `(g)` failed with `(RICH_MISFIRE, VALID)`; only `(c)` passed.
- **Step 1 (probe):** `NOREPRO D2` (exit 1; baseline `REPRO D2 ... =RICH_MISFIRE` is absent).
- **Step 2 (new tests):** `7 passed in 0.39s` (exit 0; matches C1 expectation `7 passed`).
- **Step 3 (gaslab suite):** `345 passed, 1 skipped, 4 deselected in 18.71s` (exit 0; matches C1 expectation `345 passed, 1 skipped, 4 deselected`).
- **Step 4 (wired suite):** `282 passed in 35.44s` (exit 0; unchanged from base P3).
- **Step 5 (ui suite):** `144 passed in 14.44s` (exit 0; unchanged from base P3).
- **Static & anti-orphan:** `py_compile` exit 0, `ruff check` `All checks passed!` (exit 0), `ruff check --select S` `All checks passed!` on `rule_engine.py` and `--ignore S101` on tests (exit 0), `pyright` `0 errors, 0 warnings, 0 informations` (exit 0); all 3 new ontology keys read in `rule_engine.py`; 0 remaining references to `triangle_sum_threshold`.
- **Mutant matrix (R4 + C1):** all 7 mutants killed (`M_drop_co_co2` → `(e)`, `M_loosen_co_co2_le` → `(e)`, `M_drop_hc_le_100` → `(c),(d)`, `M_drop_lambda` → `(d)`, `M_drop_co_gt_1` → `(f)`, `M_loosen_co_ge_1` → `(f)`, `M_swap_order` → `(g)`), and Step-3 candidates confirmed incapable of reproducing the asserted verdict by themselves for `(e)`, `(f)`, `(g)`.

## Criteria
| # | Criterion | Status | Evidence |
|---|---|---|---|
| 1 | Verification steps 1–6 print the expected after-state (adjusted per C1/C3: Step 1 `NOREPRO D2`, Step 2 `7 passed`, Step 3 `345 passed, 1 skipped, 4 deselected`, Step 4 `282 passed`, Step 5 `144 passed`, Step 6 write-scope clean) | MET | Step 1 `NOREPRO D2` (exit 1); Step 2 `7 passed in 0.39s` (exit 0); Step 3 `345 passed, 1 skipped, 4 deselected in 18.71s` (exit 0); Step 4 `282 passed in 35.44s` (exit 0); Step 5 `144 passed in 14.44s` (exit 0); Step 6 shows only the 12 paths of `### Files to touch ###`. |
| 2 | Scope check (`git status --porcelain` + `git diff 265c4033 --stat` per C3) lists only paths named in `### Files to touch ###` | MET | `git diff 265c4033 --stat` lists the 9 modified files and `git status --porcelain` additionally lists the 3 untracked deliverables (`test_t_aud_673_d2_collision_rich_gate.py`, progress note, RESULT) — all 12 match `### Files to touch ###` with zero extra files. |

## Decisions the task did not specify
- **C1(e)–(g) concrete gas readings:** Chosen and measured to isolate each boundary while excluding Step-3 fall-through interference via `nox=150`:
  - `(e)` `GasReading(hc=50, co=0.5, co2=14.5, o2=2.2, nox=150)` (`co + co2 == 15.0` exact in binary64, `λ = 1.0867`, `sum = 17.2`, Step-3 `['VVT_FAILURE']`).
  - `(f)` `GasReading(hc=2000, co=1.0, co2=12.0, o2=2.1, nox=150)` (`co == 1.0` exact, `λ = 0.9887 < 1.0`, `sum = 15.1`, Step-3 `['POA_SIGNATURE', 'VVT_FAILURE', 'INCOMPLETE_OXIDATION']`, excludes Step-3 `RICH_MISFIRE` because `nox > 100`).
  - `(g)` `GasReading(hc=80, co=4.0, co2=9.8, o2=2.1, nox=150)` (`hc <= 100`, `co + co2 = 13.8 < 15.0`, `λ = 0.9705 < 1.0`, `co > 1.0`, `sum = 15.9 <= 16.0` so it also fails the red gate on base; Step-3 `['VVT_FAILURE']`).
- **Per-PIN choices 1–6:** Applied exactly as approved in the plan (per C4) and documented in `apps/wired/audit_tasks/progress_notes/T-AUD-804.md` § Plan § 2–3.
- **No git commit in worktree:** Per lane rules and C3, edits are left uncommitted in worktree `C:\4DApp\.agy\T-AUD-804` (`agy/T-AUD-804`) for Cowork to commit on promote into `audit-T-AUD-fixes-20261211`; git branch/log paste skipped per lane rules.

## Pre-existing changes preserved
None — starting worktree on `BASE = 265c4033` was clean (`git status --porcelain` empty), and no parallel row files are present.

## Rollback
In worktree `C:\4DApp\.agy\T-AUD-804`: `git restore -- labs/gaslab/gaslab/rule_engine.py labs/gaslab/gaslab/data/gas_lab_ontology.yaml labs/gaslab/docs/DLD_GASLab.md labs/gaslab/tests/unit/test_rule_engine.py labs/gaslab/tests/unit/test_t_aud_740_mutants.py labs/gaslab/tests/unit/test_t_gasa_18_co_normal_max.py labs/gaslab/tests/unit/test_t_gasa_2_collision_validity.py labs/gaslab/tests/unit/test_t_p8_7_hc_discriminator.py labs/gaslab/tests/unit/test_validators.py` and remove the 3 untracked deliverables (`labs/gaslab/tests/unit/test_t_aud_673_d2_collision_rich_gate.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-804.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-804.md`).

## Remaining risks or uncertainties
- `labs/gaslab/docs/DLD_GASLab.md` line 214 still has a prose summary sentence referencing the older collision wording; left untouched to stay strictly within `### Files to touch ###` (line 272 only, per R5).
- Fall-through catch-all verdict (`VVT_FAILURE` / `INCOMPLETE_COMBUSTION`) and `_specificity` tie-breaking are explicitly out of scope (tracked under T-AUD-803 and T-AUD-805); `labs/gaslab/graph/v2_docs/ingest_ready/` and `FACT*.csv` resyncs are Cowork's post-acceptance step.
