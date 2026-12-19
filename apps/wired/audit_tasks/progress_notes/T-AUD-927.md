# Progress Note — T-AUD-927

## Readiness challenge
- **(a) Starting state matches task:** Yes — `git status --porcelain` clean, branch `agy/T-AUD-927` (expected per lane rules), `BASE = 00a1f447`, `G0 = 6` `"tier": "GATING"` rows in `labs/comlab/registry/rules/non_starter.json`, all 5 precondition paths present (`checked`), and BASE verification steps 3–6 match task expectations (`1351 passed, 5 skipped`; `342 passed`; `REPRO D9 ...`; `Accuracy Cases: 120/274 passed (43.80%)`).
- **(b) Test fails for intended reason:** Yes — probe `D9.py` prints `REPRO D9 rpm 800 co2 12 -> NS-001 0.8, NS-002 0.8` because `co2 lt 5.0` is `SUGGESTIVE` instead of `GATING` in NS-001 and NS-002; NEW test case (a) (`rpm=800.0, co2=12.0`) fails on BASE for the same reason while (b) and (c) pass.
- **(c) Independently derived decisive expected value compared with test:** From `_score_rule` (`integration_shim.py:1218-1258`) with `base_weight=0.8`, `_TIER_BONUS_SUGGESTIVE=0.05`, `confidence_ceiling=0.85`, and GATING giving no score bonus: with `co2 lt 5.0` as `GATING`, (a) `rpm=800.0, co2=12.0` fails GATING -> `None` (BASE `0.8`); (b) `rpm=250.0, co2=3.0` passes GATING + `rpm < 400` SUGGESTIVE (+0.05) -> `0.85` (BASE `0.85`); (c) `rpm=800.0, co2=1.16` passes GATING with no SUGGESTIVE match -> `0.8` (`not None`; BASE `0.85`). Matches R3.
- **(d) No contradiction or missing decision prevents implementation:** None — R1, R2, R3, R4, and lane rules are consistent and unambiguous.
- **(e) Teach-back:** Promote the `co2 lt 5.0` OBD evidence row from `SUGGESTIVE` to `GATING` in `NS-001` and `NS-002` in `non_starter.json`, re-pin `test_ns001_co2_gating` in `test_non_starter_rules.py`, and add `test_t_aud_927_ns_co2_gating.py`. The decisive check is that `D9.py` flips from `REPRO D9` to `NOREPRO D9`, all 6 cases in `test_t_aud_927_ns_co2_gating.py` pass, full `comlab` (+6) and `wired` suites pass, and `v7/run_suite.py` stays at `120/274 (43.80%)`.

## Assumptions worked past
- None.

## BASE verification outputs (`00a1f447`)
- Import check (`PYTHONPATH=$PWD/labs/comlab;$PWD/apps/wired`):
  - `registry.__file__`: `C:\4DApp\.agy\T-AUD-927\labs\comlab\registry\__init__.py`
  - `wired.__file__`: `C:\4DApp\.agy\T-AUD-927\apps\wired\wired\__init__.py`
- Step 1 (`G0`): `6`
- Step 3 (`labs/comlab` pytest): `1351 passed, 5 skipped in 12.71s` (`case_library.html` restored with `git restore`)
- Step 4 (`apps/wired` pytest): `342 passed in 76.79s (0:01:16)`
- Step 5 (`D9.py`): `REPRO D9 rpm 800 co2 12 -> NS-001 0.8, NS-002 0.8 vs no non_starter rule (descriptions: differentiated from misfire by rpm < 400 and CO2 < 5 %)`
- Step 6 (`v7/run_suite.py`): `Accuracy Cases: 120/274 passed (43.80%)`

## Red gate on BASE (`00a1f447`)
- `pytest -p no:cacheprovider -v registry/tests/test_t_aud_927_ns_co2_gating.py`:
  - `2 failed, 4 passed in 0.59s`
  - Failed: `test_running_misfire_high_co2_blocked[NS-001-LEAN_MISFIRE]` (`AssertionError: assert 0.8 is None`), `test_running_misfire_high_co2_blocked[NS-002-RICH_MISFIRE]` (`AssertionError: assert 0.8 is None`)
  - Passed: both `test_cranking_low_co2_fires_at_ceiling` (b) and both `test_real003_live_rpm_low_co2_still_fires` (c)

## VERIFICATION GATE
- Verdict: `CLEAN`
- Step 1 (`"tier": "GATING"` count in `labs/comlab/registry/rules/non_starter.json`): `8` (BASE `6`, `G0 + 2`) — PASS
- Step 2 (targeted pytest `test_t_aud_927_ns_co2_gating.py` + `test_non_starter_rules.py`): `37 passed in 0.59s` — PASS
- Step 3 (full `labs/comlab` pytest + `git restore labs/comlab/registry/docs/case_library.html`): `1357 passed, 5 skipped in 11.38s` (BASE `1351 + 6`, 0 failed, 0 errors) — PASS
- Step 4 (full `apps/wired` pytest): `342 passed in 75.64s (0:01:15)` (equal to BASE `342 passed`, 0 failed, 0 errors) — PASS
- Step 5 (probe `audit/logic_20261213/probes/T-AUD-776/D9.py`): `NOREPRO D9` (flipped from BASE `REPRO D9 ...`) — PASS
- Step 6 (`apps/wired/v7/run_suite.py`): `Accuracy Cases: 120/274 passed (43.80%)` (equal to BASE `120/274 passed (43.80%)`) — PASS
- Step 7 (`git status --porcelain`): only task write-scope paths (no `case_library.html`, no cache files, no commits per agy lane rules) — PASS

## CODE REVIEW
- **Scope (BLOCKING):** PASS. Only `labs/comlab/registry/rules/non_starter.json` (2 lines: `co2 lt 5.0` tier `SUGGESTIVE` -> `GATING` in NS-001 and NS-002), `labs/comlab/registry/tests/test_non_starter_rules.py` (R2 re-pin of `test_ns001_co2_gating` only), and `labs/comlab/registry/tests/test_t_aud_927_ns_co2_gating.py` (NEW 6-case regression test) were touched, plus this note and `RESULT_T-AUD-927.md`. Out-of-scope items (`integration_shim.py`, `rpm` rows, NS-003+) are untouched.
- **Contracts (BLOCKING):** PASS. No new payload fields introduced; `co2` PID is already mapped and consumed by `integration_shim._PID_DISPATCH` and `_check_obd_evidence`.
- **Provenance (BLOCKING):** PASS. Numeric thresholds in `non_starter.json` retain `"wiki_ref": "GAS_VOCABULARY \u00a72"`; test literals carry `# wiki:` citations.
- **Boundaries (BLOCKING):** PASS. No cross-lab imports added; test imports only `registry` inside `labs/comlab`.
- **Tests:** PASS. Pure unit tests, no network, red-gated on BASE (`2 failed, 4 passed`), green after R1 (`37 passed` targeted, `1357 passed, 5 skipped` comlab).
- **Static checks:** `py_compile` exit 0 on both `.py` files; `py -m ruff check` `All checks passed!`; `py -m ruff check --select S` only `S101` (`assert` in pytest tests, 0 non-S101 issues); `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` 0 errors on `test_t_aud_927_ns_co2_gating.py` (1 pre-existing `reportOperatorIssue` on untouched line 429 of `test_non_starter_rules.py`).

## Time
| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-19T10:50:31Z | 2026-12-19T10:55:56Z | 5.4 | ABSENT |
