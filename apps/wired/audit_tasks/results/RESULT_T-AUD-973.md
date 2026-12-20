# Result

## Status
completed

## Summary
Implemented GASLab's new pre-O2-sensor upstream exhaust-leak state `EXHAUST_AIR_LEAK_UPSTREAM` (`GASWIKI-05 §FAULT_EXHAUST_AIR_LEAK`, `RULING_963` 963-Q14) and wired its COMLab consumer (`EL-001` in `labs/comlab/registry/rules/exhaust_leak.json`) plus enum/family/hint mirrors, incorporating Cowork plan corrections C1 (`hc <= rich_ndir_hc_min` = 1000 ppm chased-misfire guard + test `(d)`), C2 (slow generative tests and `descriptor.py` left untouched), and C3 (`schema_v2.py` `ChemistryState` docstring 35 -> 36).

### Time

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| plan | 2026-12-19T07:39:06Z | 2026-12-19T07:46:33Z | 7.5 | ABSENT |
| implement | 2026-12-19T07:55:50Z | 2026-12-19T08:04:52Z | 9.0 | ABSENT |

### v7 Accuracy Score (R5 — reported, never tuned)
- **BASE (`6cdc7410`):** `Accuracy Cases: 120/274 passed (43.80%)`
- **After:** `Accuracy Cases: 120/274 passed (43.80%)`

### R2 Grid Counts (1,032 R1-box points; 568 triangle-valid)

| State | `BASE` (all trims) all / valid | After `trim in (None, 0.0, 9.9)` all / valid | After `trim in (10.0, 15.0)` all / valid | After `O2 <= 2.0` (306 valid) | After `O2 > 2.0` (262 valid) |
|---|---:|---:|---:|---:|---:|
| `SAMPLE_INVALID` | 464 / 0 | 464 / 0 | 464 / 0 | 0 | 0 |
| `EXHAUST_AIR_LEAK_UPSTREAM` | 0 / 0 | 0 / 0 | 459 / 459 | 252 | 207 |
| `POA_SIGNATURE` | 49 / 49 | 49 / 49 | 49 / 49 | 49 | 0 |
| `RICH_MISFIRE` | 76 / 76 | 76 / 76 | 43 / 43 | 0 | 43 |
| `IGNITION_MISFIRE` | 12 / 12 | 12 / 12 | 12 / 12 | 0 | 12 |
| `INCOMPLETE_COMBUSTION` | 91 / 91 | 91 / 91 | 5 / 5 | 5 | 0 |
| `UNCLASSIFIED` | 150 / 150 | 150 / 150 | 0 / 0 | 0 | 0 |
| `EXHAUST_AIR_LEAK` | 76 / 76 | 76 / 76 | 0 / 0 | 0 | 0 |
| `RICH_MIXTURE` | 56 / 56 | 56 / 56 | 0 / 0 | 0 | 0 |
| `INCOMPLETE_OXIDATION` | 41 / 41 | 41 / 41 | 0 / 0 | 0 | 0 |
| `CATALYST_NOT_LIGHTING_OFF` | 17 / 17 | 17 / 17 | 0 / 0 | 0 | 0 |

With `fuel_trim in (None, 0.0, 9.9)`, 0 of 1,032 points change vs `BASE`. With `fuel_trim in (10.0, 15.0)`, all 459 triangle-valid R1-box points with `hc <= 1000` emit `EXHAUST_AIR_LEAK_UPSTREAM`, while the 109 `hc=1200 > rich_ndir_hc_min` points remain excluded per C1 (`49 POA_SIGNATURE`, `43 RICH_MISFIRE`, `12 IGNITION_MISFIRE`, `5 INCOMPLETE_COMBUSTION`).

## Files changed

**Modified (16):**
- `labs/gaslab/gaslab/contracts.py` — added `ChemicalSignature.EXHAUST_AIR_LEAK_UPSTREAM` (35 -> 36).
- `labs/gaslab/gaslab/family_map.py` — mapped `ChemicalSignature.EXHAUST_AIR_LEAK_UPSTREAM -> "exhaust_leak"`.
- `labs/gaslab/gaslab/data/gas_lab_ontology.yaml` — added `EXHAUST_AIR_LEAK_UPSTREAM` with exact R1 bounds (`co 0.9–5.5`, `o2 0.6–3.1`, `co2 9.9–14.2`, `lambda 0.87–1.12`, `fuel_trim_min 10.0`) and wiki/`RULING_963` citations.
- `labs/gaslab/gaslab/rule_engine.py` — added `_is_upstream_exhaust_air_leak` (including C1 `reading.hc <= collision["rich_ndir_hc_min"]`), wired before collision rule in `_definitive_match`, skipped `EXHAUST_AIR_LEAK_UPSTREAM` in `_matching_fault_candidates`.
- `labs/comlab/comlab/schemas/vocabulary.py` — mirrored `EXHAUST_AIR_LEAK_UPSTREAM` in `ChemicalSignature` (35 -> 36) with `# consumer: registry/rules/exhaust_leak.json EL-001`.
- `labs/comlab/registry/schema_v2.py` — mirrored `EXHAUST_AIR_LEAK_UPSTREAM` in `ChemistryState` and updated docstring count 35 -> 36 (C3).
- `labs/comlab/registry/integration_shim.py` — added `ChemistryState.EXHAUST_AIR_LEAK_UPSTREAM: frozenset({FaultFamily.EXHAUST_LEAK})` to `_CHEMISTRY_FAMILY_HINTS`.
- `labs/comlab/registry/rules/exhaust_leak.json` — added second `DEFINITIVE` `chemistry_evidence` row (`EXHAUST_AIR_LEAK_UPSTREAM`) and `source_wiki_refs` entry to `EL-001` only (`EL-002`/`EL-003` unchanged).
- `labs/gaslab/tests/unit/test_contracts.py` — updated enum count 35 -> 36 and asserted `EXHAUST_AIR_LEAK_UPSTREAM` membership.
- `labs/gaslab/tests/unit/test_ontology.py` — updated fault count 34 -> 35.
- `labs/gaslab/tests/unit/test_resolution.py` — updated fault count 34 -> 35.
- `labs/gaslab/tests/unit/test_rule_engine_reachability.py` — added trim-gated reachability probe for `EXHAUST_AIR_LEAK_UPSTREAM`.
- `labs/gaslab/tests/unit/test_validators.py` — added the 2 `REASONING_RESOLVED` pairs (`CATALYST_OVERWHELMED`, `GDI_INTAKE_VALVE_CARBON`) and trim-gated probe in `test_chemical_signature_30_values_emit`.
- `labs/comlab/tests/e2e/test_chemical_signature_surface.py` — updated count 35 -> 36 and asserted `EXHAUST_AIR_LEAK_UPSTREAM`.
- `labs/comlab/tests/unit/test_vocabulary.py` — updated `ChemicalSignature` count 35 -> 36 and added `EXHAUST_AIR_LEAK_UPSTREAM` to `_WIKI_PENDING`.
- `labs/comlab/registry/tests/test_schema_v2.py` — updated `ChemistryState` count 35 -> 36.

**Created (4):**
- `labs/gaslab/tests/unit/test_t_aud_973_upstream_exhaust_leak.py` — NEW GASLab unit tests covering R4(a), R4(b), R4(c), C1(d), guards, and ontology bounds.
- `labs/comlab/registry/tests/test_t_aud_973_upstream_leak_routes.py` — NEW COMLab registry routing and ingestion validation tests.
- `apps/wired/audit_tasks/progress_notes/T-AUD-973.md` — progress note with baseline, readiness challenge, R2 survey, approved plan, implementation summary, `VERIFICATION GATE`, `CODE REVIEW`, and `## Time`.
- `apps/wired/audit_tasks/results/RESULT_T-AUD-973.md` — this result file.

*(Per C2, `labs/gaslab/tests/generative/test_noise.py`, `test_overlap.py`, `test_combinatorial.py`, and `tests/fixtures/descriptor.py` were left untouched.)*

## Commands executed
All Python/pytest commands ran from `C:\4DApp\.agy\T-AUD-973` using `C:/4DApp/.venv/Scripts/python.exe` with `PYTHONDONTWRITEBYTECODE=1` and `PYTHONPATH="$PWD\labs\gaslab;$PWD\labs\comlab;$PWD\apps\wired"`:
1. Environment & worktree import verification (`gaslab`, `comlab`, `wired`, `registry` all resolved inside `C:\4DApp\.agy\T-AUD-973`).
2. Red gate on both NEW test files before any production edit (`pytest -p no:cacheprovider -q`).
3. Scoped GASLab (`116 passed, 1 skipped`) and COMLab (`79 passed`) test runs during inner loop.
4. `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, and `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on touched/created `.py` files.
5. R2 after-grid script (1,032 R1-box points) and `audit/tools/isolation.py`.
6. R4 mutant check (temporarily bypassed `fuel_trim` gate in `_is_upstream_exhaust_air_leak`, ran `test_t_aud_973_upstream_exhaust_leak.py`, verified all 4 `(b)` cases failed, restored immediately).
7. Full Verification steps 1–5 (plus `git restore labs/comlab/registry/docs/case_library.html` after step 2).

## Validation evidence

### Verification steps 1–5 (after implementation)
```text
# 1. labs/gaslab
632 passed, 1 skipped, 4 deselected in 31.83s   (exit 0; BASE 611 + 21 NEW)

# 2. labs/comlab (followed by git restore labs/comlab/registry/docs/case_library.html)
1357 passed, 5 skipped in 13.40s                (exit 0; BASE 1352 + 4 NEW + 1 parametrized EL-001 row in test_t_aud_904)

# 3. apps/wired
337 passed in 85.12s (0:01:25)                  (exit 0; BASE 337)

# 4. apps/wired/v7/run_suite.py
Accuracy Cases: 120/274 passed (43.80%)         (exit 0; BASE 120/274 passed (43.80%))
```

### Red gate & R4 mutant evidence
- **Red gate (before prod edits):** `test_t_aud_973_upstream_exhaust_leak.py` -> `14 failed, 7 passed` (`AttributeError: EXHAUST_AIR_LEAK_UPSTREAM`); `test_t_aud_973_upstream_leak_routes.py` -> `3 failed, 1 passed` (`'no_fault' == 'exhaust_leak'`).
- **R4 Mutant (dropping `fuel_trim` condition in `_is_upstream_exhaust_air_leak`):** `test_t_aud_973_upstream_exhaust_leak.py` -> `4 failed, 17 passed` — all four `(b)` cases (`None`, `0.0`, `-15.0`, `9.9`) failed (`assert EXHAUST_AIR_LEAK_UPSTREAM is not EXHAUST_AIR_LEAK_UPSTREAM`); condition restored before final verification.

### Static checks & isolation
- `py_compile`: exit 0 on all 16 touched/created `.py` files.
- `ruff check`: `All checks passed!` on all 16 `.py` files.
- `ruff check --select S`: `All checks passed!` on all 6 production `.py` files.
- `pyright`: 0 errors on all touched/created lines across `contracts.py`, `family_map.py`, `rule_engine.py`, `vocabulary.py`, `schema_v2.py`, `test_t_aud_973_upstream_exhaust_leak.py`, and `test_t_aud_973_upstream_leak_routes.py`; 1 pre-existing error on untouched `labs/comlab/registry/integration_shim.py:1147` (`reportOperatorIssue`).
- `audit/tools/isolation.py`: `violations: 1` (pre-existing `labs/comlab/registry/tests/test_t_aud_775_d8.py:5`).

## Criteria

| # | Criterion | Status | Evidence |
|---|---|---|---|
| 1 | Every Verification step prints the after-state it names. | MET | Step 1: `632 passed, 1 skipped, 4 deselected` (`611 + 21 NEW`); Step 2: `1357 passed, 5 skipped` (`1352 + 5 NEW`); Step 3: `337 passed`; Step 4: `Accuracy Cases: 120/274 passed (43.80%)`; Step 5: `git status --porcelain` shows only write-scope files (no commits per worktree lane rules). |
| 2 | The plan carries the R2 grid counts on `BASE`; the RESULT carries them after. | MET | `progress_notes/T-AUD-973.md` §R2 Survey carries the `BASE` 1,032-point grid table; this RESULT §Summary carries the before/after comparison table (`459` `EXHAUST_AIR_LEAK_UPSTREAM` at `trim >= 10.0`, `0` changed at `trim < 10.0` or `None`). |
| 3 | This row's changes touch only paths named in `### Files to touch ###` and in the approved plan. | MET | Verified via `git status --porcelain`; every modified/created path is in `### Files to touch ###` / Cowork-approved plan (C2-dropped slow generative tests untouched). |

## Decisions the task did not specify
- **Enum name:** `EXHAUST_AIR_LEAK_UPSTREAM` (matches `<BASE>_<QUALIFIER>` convention alongside `EXHAUST_AIR_LEAK`).
- **Rule placement:** `_is_upstream_exhaust_air_leak` invoked in `rule_engine._definitive_match` immediately before the Pri-80 collision rule (plus skip in `_matching_fault_candidates`), handling both `O2 <= 2.0` and `O2 > 2.0` halves of the R1 box and giving `rank_candidates()`/`classify_top3()` parity automatically.
- **Fuel-trim threshold:** One-sided floor `fuel_trim >= 10.0` (`fuel_trim_min: 10.0` in YAML), relying on the idle closed-loop fuel trim reading at `STABILIZED_IDLE` (T-AUD-993 out of scope).
- **HC/NOx bounds in YAML:** Analyser envelope (`hc: 0..20000`, `nox: 0..5000`, `GAS_VOCABULARY §2`) so no domain number outside R1 is invented, combined with Cowork C1 `reading.hc <= collision["rich_ndir_hc_min"]` (1000 ppm) in `_is_upstream_exhaust_air_leak`.
- **COMLab consumer:** Added `EXHAUST_AIR_LEAK_UPSTREAM` as a second `DEFINITIVE` `chemistry_evidence` row on existing pre-cat rule `EL-001` in `exhaust_leak.json` (plus `_CHEMISTRY_FAMILY_HINTS` entry in `integration_shim.py`), keeping `len(rs.rules) == 3` and `len(router.rules) == 84`.
- **Wiki-pending drift guard:** Added `"EXHAUST_AIR_LEAK_UPSTREAM"` to `_WIKI_PENDING` in `labs/comlab/tests/unit/test_vocabulary.py` because wiki edits are explicitly out of scope.

## Pre-existing changes preserved
- `apps/wired/audit_tasks/T-AUD-973_new_construct_upstream_exhaust_leak_state_973(3).md` (modified by Cowork prior to this run to record `Plan: APPROVED` and corrections C1–C3; preserved untouched).

## Rollback
No commits were made in this worktree (per worktree lane rules, Cowork commits on promotion). To revert all changes in the worktree: `git restore -- labs/` and remove the untracked files `labs/gaslab/tests/unit/test_t_aud_973_upstream_exhaust_leak.py`, `labs/comlab/registry/tests/test_t_aud_973_upstream_leak_routes.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-973.md`, and `apps/wired/audit_tasks/results/RESULT_T-AUD-973.md`.

## Remaining risks or uncertainties
- **Known residual false-pass risk (C1 — Cowork ruling: accepted, no new number):** A chased rich misfire with HC in the **300–1000 ppm** sliver (`<= rich_ndir_hc_min`) whose gases fall inside the R1 box (`CO 0.9–5.5 %`, `O2 0.6–3.1 %`, `CO2 9.9–14.2 %`, `λ 0.87–1.12`) and whose caller supplies `fuel_trim >= +10.0 %` will emit `EXHAUST_AIR_LEAK_UPSTREAM` rather than `RICH_MISFIRE`. Above `1000 ppm`, C1 keeps it on `RICH_MISFIRE`.
- **`fuel_trim` semantic scope (T-AUD-993):** This implementation relies on `fuel_trim` carrying the idle closed-loop fuel trim at `STABILIZED_IDLE`; if T-AUD-993 later splits idle vs 2500-RPM trim parameters, `_is_upstream_exhaust_air_leak` should read the idle parameter.
- **Pre-existing non-blocking diagnostics:** `labs/comlab/registry/integration_shim.py:1147` has 1 pre-existing pyright error on an untouched line; `labs/comlab/registry/tests/test_t_aud_775_d8.py:5` is 1 pre-existing `isolation.py` test-file violation.

## Cowork review correction (2026-12-19)
Second review (Opus read-only, `recheck/reviews/T-AUD-973-R_review.md`) APPROVE-WITH-NOTES; note 1 upheld: with
fuel_trim >= +10 % the new branch also takes readings of the CATALYST_OVERWHELMED box (HC >= 200, CO >= 1.0,
CO2 <= 12; a misfire ahead of the catalyst, HC 200-1000) and of the CATALYST_NOT_LIGHTING_OFF box where O2 0.6-1.7
and CO 0.9-2.0. Known residual false-pass risk of the same class as the accepted RICH_MISFIRE HC 300-1000 sliver;
no new number. Follow-up row T-AUD-1042 decides these pairs with evidence.
