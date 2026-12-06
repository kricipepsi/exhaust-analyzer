# T-AUD-152 progress note — v1 test retirement, slice 3 (test_symptom_prior.py, test_tag_discriminator.py)

## Readiness

- (a) Starting state matches the task: `git branch --show-current` = `fix/T-AUD-152`; `git status --porcelain` empty;
  HEAD `f8f232be` (Ledger: T-AUD-151 accepted). COMLab suite `595 passed in 11.62s` → start count **S = 595**
  (649 P2 minus the earlier slices' deletions); no failed or error count. Preconditions printed `checked`, no `MISSING`.
- (b) Step 1 fails for the intended reason: `SLICE FAIL T-AUD-152 27 error(s)` (= P1); each ERROR line says the test is
  still defined and takes the v1 fixture `router` / names the v1 switch.
- (c) Independent expected value: both tables load in `FaultAtlasRouter.__init__` whatever the flag
  (`comlab/core/fault_atlas_router.py:636` `_load_prior_table()`, `:747-748` discriminator table), so the 6 SHARED
  tests should pass on v2 → expected `deleted 21 kept 6`, and N = 595 − 21 = **574**.
- (d) No contradiction: R1/R2/R3 fix every decision; all four writes are in `### Files to touch ###`.
- (e) Teach-back: delete the 21 V1_ONLY tests, switch both `router` fixtures to the v2 default and keep the 6 SHARED
  tests that pass on it, removing helpers and imports that nothing uses any more. Done is step 1 printing
  `SLICE OK T-AUD-152 deleted <D> kept <K>`, step 2 printing nothing, and step 3 all-passed with S − N ≥ D.

### Assumptions worked past

- Convert = drop `use_v2_registry=False` from the module `router` fixture (the default is `True`,
  `fault_atlas_router.py:610`); this is the only v1 switch the SHARED tests reach.
- R3 in `test_tag_discriminator.py`: once its V1_ONLY tests go, `_make_request` and `_make_sanitized` have no user, so
  they go, and so do the imports only they used (`uuid4`, the `comlab.schemas.ingestion` names, and every
  `comlab.schemas.vocabulary` name except `DTCRoutingTag`). In `test_symptom_prior.py`, `_make_request` stays
  (`test_ctxmod_v2_path` uses it) and `_sanitized` goes.
- SOFT finding (CONTRADICTION, recorded in `T-AUD-152.blocker.json`, `stopped: false`): R2 converts by dropping
  `use_v2_registry=False` only, but `v1_slice_check.py:61` also fails a kept SHARED test whose parameter is named
  `router` (docstring `:6`: "converted tests use `router_v2`"). After commit `6998d270`, step 1 printed
  `SLICE FAIL T-AUD-152 6 error(s)`, all "takes the v1 fixture `router`". Chosen interpretation: rename the converted
  fixture to `router_v2` in both files (commit `a4cbde18`, identifier only, no assert value changed).
- Module docstrings still list the criteria (a)-(e) of the deleted tests; left as is (R3: change no other text).

## Decisions — the 27 tests

| # | file | test | class | decision | v2 failure line |
|---|---|---|---|---|---|
| 1 | test_symptom_prior.py | `test_prior_lifts_misfire_family` | V1_ONLY | DELETED | — |
| 2 | test_symptom_prior.py | `test_prior_does_not_affect_non_target_family` | V1_ONLY | DELETED | — |
| 3 | test_symptom_prior.py | `test_prior_respects_score_cap` | V1_ONLY | DELETED | — |
| 4 | test_symptom_prior.py | `test_prior_bounded_on_non_misfire_scenario` | V1_ONLY | DELETED | — |
| 5 | test_symptom_prior.py | `test_blank_symptom_neutral` | V1_ONLY | DELETED | — |
| 6 | test_symptom_prior.py | `test_unknown_symptom_neutral` | V1_ONLY | DELETED | — |
| 7 | test_symptom_prior.py | `test_none_symptom_neutral` | V1_ONLY | DELETED | — |
| 8 | test_symptom_prior.py | `test_prior_table_loaded` | SHARED | KEPT | — |
| 9 | test_symptom_prior.py | `test_hard_start_cold_prior` | SHARED | KEPT | — |
| 10 | test_symptom_prior.py | `test_non_starter_prior` | SHARED | KEPT | — |
| 11 | test_symptom_prior.py | `test_ctxmod_inert_when_off` | V1_ONLY | DELETED | — |
| 12 | test_symptom_prior.py | `test_ctxmod_modulates_prior` | V1_ONLY | DELETED | — |
| 13 | test_symptom_prior.py | `test_ctxmod_caps_at_065` | V1_ONLY | DELETED | — |
| 14 | test_tag_discriminator.py | `test_catalyst_history_lifts_catalyst_family` | V1_ONLY | DELETED | — |
| 15 | test_tag_discriminator.py | `test_lean_history_lifts_lean_family` | V1_ONLY | DELETED | — |
| 16 | test_tag_discriminator.py | `test_misfire_history_lifts_misfire_family` | V1_ONLY | DELETED | — |
| 17 | test_tag_discriminator.py | `test_bounded_discriminator_does_not_override_strong_contradiction` | V1_ONLY | DELETED | — |
| 18 | test_tag_discriminator.py | `test_discriminator_respects_score_cap` | V1_ONLY | DELETED | — |
| 19 | test_tag_discriminator.py | `test_empty_routing_tags_neutral` | V1_ONLY | DELETED | — |
| 20 | test_tag_discriminator.py | `test_unmapped_tag_neutral` | V1_ONLY | DELETED | — |
| 21 | test_tag_discriminator.py | `test_tag_not_in_table_neutral` | V1_ONLY | DELETED | — |
| 22 | test_tag_discriminator.py | `test_discriminator_table_loaded` | SHARED | KEPT | — |
| 23 | test_tag_discriminator.py | `test_all_mapped_families_are_valid` | SHARED | KEPT | — |
| 24 | test_tag_discriminator.py | `test_all_mapped_tags_are_valid_dtc_routing_tags` | SHARED | KEPT | — |
| 25 | test_tag_discriminator.py | `test_multiple_tags_independent_lifts` | V1_ONLY | DELETED | — |
| 26 | test_tag_discriminator.py | `test_poa_history_lifts_mechanical_wear` | V1_ONLY | DELETED | — |
| 27 | test_tag_discriminator.py | `test_ecu_internal_history_lifts_ecu_fault` | V1_ONLY | DELETED | — |

D = 21, K = 6, DELETED-ON-V2 = 0. The 6 SHARED tests passed on v2 on the first run
(`pytest -q tests/unit/test_symptom_prior.py tests/unit/test_tag_discriminator.py` → `7 passed`, the 7th being the
untouched `test_ctxmod_v2_path`), as readiness line (c) predicted.

R3 removals: `test_symptom_prior.py` `_sanitized` (only the deleted tests used it; `_make_request` stays for
`test_ctxmod_v2_path`). `test_tag_discriminator.py` `_make_request`, `_make_sanitized`, and their imports `uuid4`,
the `comlab.schemas.ingestion` block, and every `comlab.schemas.vocabulary` name except `DTCRoutingTag`. Section
comment headers left with no test under them were removed with their tests.

## VERIFICATION GATE

Run in Git Bash from `C:/4DApp/repo/labs/comlab`, `PYTHONDONTWRITEBYTECODE=1`, at HEAD `a4cbde18`:
- Step 1 `v1_slice_check.py T-AUD-152 | tail -3` → `SLICE OK T-AUD-152 deleted 21 kept 6` (no `ERROR` line; before
  any edit it was `SLICE FAIL T-AUD-152 27 error(s)` = P1).
- Step 2 `rg -n "use_v2_registry=False|USE_V2_REGISTRY.{0,4}0|execute_triage_loop" <2 files>` → no output, exit 1.
- Step 3 `pytest -p no:cacheprovider -q tests | tail -1` → `574 passed in 9.65s` (no failed/error/skipped);
  S − N = 595 − 574 = 21 ≥ D = 21.
- `git status --porcelain` → only `?? apps/wired/audit_tasks/progress_notes/T-AUD-152.md` (plus the blocker JSON and
  RESULT written after it).

## CODE REVIEW

- `py -m py_compile` both files: OK. `py -m ruff check` both files: `All checks passed!`.
- `py -m ruff check --select S`: 18 × S101 (`assert` in pytest tests), all on kept assert lines (unchanged, or changed only by the
  `router_v2` rename); inherent to pytest.
- pyright 1.1.410: 2 errors, both pre-existing in unchanged `_make_request` (`test_symptom_prior.py:103-104`,
  `maf_status`/`map_status`); the HEAD copies had 4 (the same 2 in each file; the `test_tag_discriminator.py` pair went
  with its deleted `_make_request`).
- Import sanity (`from wired import diagnose`, deployed layout): `import ok`.
- Diff re-read: every changed line is a deletion under R1/R3, the fixture's `use_v2_registry=False` drop (R2), or the
  `router` → `router_v2` rename (soft finding). No assert value changed; no file outside the write scope touched.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → finish | 2026-12-06T23:00:45Z | 2026-12-06T23:03:59Z | 3 (194 s, `date -u +%s` difference) | ABSENT (not exposed to the session) |
