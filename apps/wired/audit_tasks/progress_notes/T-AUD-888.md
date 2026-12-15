# T-AUD-888 progress note

Row: T-AUD-888 (defect T-AUD-671 D15). Branch `audit-T-AUD-fixes-20261211`. BASE `28666d97`.

## Baseline (on BASE, 2026-12-15T22:58Z)

```
$ git status --porcelain            -> (empty)
$ git branch --show-current         -> audit-T-AUD-fixes-20261211
$ git rev-parse --short HEAD        -> 28666d97
Preconditions                       -> checked (no MISSING line)
Step 1 probe -> REPRO D15 score_idle=0.85 == score_accel=0.85 and _max_symptom_prior_weight/_taxonomy_backbone unread in route() vs load_state modifiers applied (0.85 vs 0.90) or unused config removed
Step 2 comlab suite -> 1273 passed, 5 skipped in 23.54s
Step 3 git status --porcelain -> (empty)
```

## Readiness

- (a) Starting state matches: clean tree, branch `audit-T-AUD-fixes-20261211`, BASE `28666d97`, probe REPRO, suite
  `1273 passed, 5 skipped` (the authoring count).
- (b) The new decisive test fails on BASE for the R1 reason (modifier unread):
  `E assert 0.09999999999999998 == 0.15000000000000002 ± 1.5e-07` in
  `test_load_state_modifier_changes_boost_under_cap` (`1 failed, 2 passed`). The two guards pass on BASE, as allowed.
- (c) Independent expected value: YAML `prior_weight 0.10`, `running_rough.modifiers` idle `1.0`,
  transient_acceleration `1.5`, cap `0.65`. Boost idle = min(0.10 x 1.0, 0.65) = 0.10; accel = min(0.10 x 1.5, 0.65)
  = 0.15. Probe fixture score 0.75 gives 0.85 vs 0.90, which is the probe's own expected text. The test computes the
  same values from the loaded YAML.
- (d) No contradiction. `_taxonomy_backbone` has no reader (`grep -rn "_taxonomy_backbone\|_load_taxonomy_backbone\|_DEFAULT_TAXONOMY_PATH" labs apps audit --include=*.py`
  finds only `fault_atlas_router.py` and the probe), so it is removed with its call and its path constant.
- (e) Teach-back: `route()` multiplies the symptom-prior weight by the YAML modifier for the request's
  `environmental_conditions.load_state`, then caps it at `max_symptom_prior_weight`, and the unread taxonomy loader
  goes. The decisive check is the probe printing `NOREPRO D15` (0.85 vs 0.90) and
  `test_load_state_modifier_changes_boost_under_cap` turning green.

## Interfaces (unchanged)

`FaultAtlasRouter.__init__(analytics, enable_delta_v2=False) -> None`; `route(sanitized: dict[str, Any]) ->
OrchestratorFinalUIOutput`. No new exception. `_load_taxonomy_backbone` and `_DEFAULT_TAXONOMY_PATH` are deleted.

Boundary cases: `environmental_conditions` absent or `None` -> `{}`; `load_state` absent, `None`, or not a key in the
symptom's `modifiers` -> unmodified `prior_weight` (no number in code, nothing fabricated); a mapping with no
`modifiers` key -> unmodified weight; the product above the cap -> the cap.

Approach chosen: cap the modified boost (`min(prior_weight x modifier, max_symptom_prior_weight)`), which is the
probe's and R2's reading ("prior boosts, each at or under `max_symptom_prior_weight`"). Rejected: cap the final
boosted score at 0.65, which would cut every boosted verdict below the abstain floor and contradicts the probe's
expected 0.85 / 0.90.

## Assumptions worked past

- Verification step 2 names `timeout 600`, but the contract caps a command at 5 minutes. I ran it with `timeout 290`;
  the suite takes about 24 s, so the result is the same.
- An unknown or absent `load_state` keeps the unmodified weight (no default modifier number in code). The task is
  silent on this case.
- The new test file was written before this note (red-gate order); no production line was edited before the note.
- Two `logger.warning` calls stay in `route()` (`symptom_prior v2: applying/boosted/new winner/skipped`). They are
  per-route decision logs, not config-load logs, so R1 does not name them; I did not change them. The two config-load
  success logs (`_load_prior_table`, `_load_discriminator_table`) are now `logger.info`; the missing/bad-file warnings
  stay. The third load log went with `_load_taxonomy_backbone`.
- The pre-existing `0.65` defaults at `__init__` and `raw.get("max_symptom_prior_weight", 0.65)` are not this row's
  change ("Do not improve adjacent code"). The new code adds no number.

## Mutants

- R1 reverted (`git show HEAD:<router>` over the file, then restored from `C:/4DApp/recheck/T-AUD-888/router_fixed.py`):
  `FAILED tests/test_t_aud_671_d15.py::test_load_state_modifier_changes_boost_under_cap`, `1 failed, 2 passed`.
- Cap line removed: `FAILED tests/test_t_aud_671_d15.py::test_modified_boost_is_capped`, `1 failed, 2 passed`.

## VERIFICATION GATE

```
Step 1: NOREPRO D15 score_idle=0.85, score_accel=0.90, unused_attrs=False      (base: REPRO D15 ... 0.85 == 0.85)
Step 2: 1278 passed, 5 skipped in 17.71s                                         (base: 1273 passed, 5 skipped)
        1278 = 1273 + 3 new (test_t_aud_671_d15.py) + 2 from parallel row T-AUD-871 commits 9c854b70, cff818e7
        (labs/comlab/registry/tests/test_t_aud_776_d7.py, re-pinned test_sf009_dtc_rows_exact). No failed, no error.
Step 3: git status --porcelain: no line for this row's code or test after commit 5cf93421. Other lines are parallel
        rows: apps/ui/app.py, labs/gaslab/gaslab/rule_engine.py, apps/ui/tests/test_t_aud_780_d4.py,
        labs/gaslab/tests/test_t_aud_673_d17.py, progress_notes/T-AUD-871*, T-AUD-884*, T-AUD-890.md.
New test alone: 3 passed (fix), 1 failed 2 passed (BASE).
py_compile: ok. ruff check: All checks passed. ruff --select S: router clean; test file S101 (pytest assert) only.
pyright 1.1.410: 0 errors, 0 warnings, 0 informations.
Import sanity (deployed layout): import ok.  isolation.py: violations: 0.
Anti-orphan: no new field, key or function; locals `_load_state`, `_modifier` read in route().
`_taxonomy_backbone` readers before removal: none (grep in labs apps audit, only the router and the probe).
Verdict: CLEAN
```

## CODE REVIEW

```
Scope: CLEAN. Router diff = R1 only (modifier + cap, taxonomy loader + call + path constant removed, 2 load logs to
       info). Test file = R2. No R3 re-pin needed: no existing test failed.
Contracts: CLEAN. No new payload field. load_state is read from symptom_dna["environmental_conditions"]["load_state"],
       the SymptomLab contract (labs/symptomlab/symptomlab/models.py:37-42).
Provenance: CLEAN. No new number; modifier values and cap come from config/symptom_prior.yaml; comment cites wiki 10
       §RULE_SYMPTOM_PRIOR, T-COMV2-CTXMOD-1.
Boundaries: CLEAN. No new import.
Tests: CLEAN. No network; shim patched with monkeypatch as in tests/unit/test_t_aud_364_router_ceiling.py.
Verdict: CLEAN
```

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement + verify | 2026-12-15T22:57:57Z | 2026-12-15T23:01:51Z | 3 (date -u arithmetic) | ABSENT |
