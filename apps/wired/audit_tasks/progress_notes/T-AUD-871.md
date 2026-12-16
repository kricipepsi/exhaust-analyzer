# T-AUD-871 progress note

Task: `apps/wired/audit_tasks/T-AUD-871_logic_fix_sf009_abstains_on_p0053_871(2).md` (T-AUD-776 D7). Plan: NONE.

## Baseline (First action, Preconditions, Verification on BASE)

```
$ cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD
audit-T-AUD-fixes-20261211
28666d97
```
BASE = `28666d97`. `git status --porcelain`: no lines.

Preconditions: `checked`, no `MISSING` line.

Verification on BASE:
```
1. REPRO D7 P0053 + o2 0.1 V -> SF-009 0.82 > SF-007 0.7000000000000001 vs SF-007 leads sensor_fault (SF-007: P0053 heater DTC; SF-009: circuit DTC P0131/P0134)
2. 765 passed, 5 skipped in 7.67s
3. (no output)
4. (no output)
```

Router check on BASE (`RegistryV2Router().route_case_with_diagnostics`, freeze-frame `o2_voltage_b1s1` 0.1):
```
['P0053'] SF-009 [('SF-009', 0.82), ('SF-007', 0.7000000000000001)]
['P0131'] SF-009 [('SF-009', 0.87), ('SF-007', 0.65)]
```

## Readiness

(a) Starting state matches the task: tree clean, branch `audit-T-AUD-fixes-20261211`, BASE `28666d97`, probe prints `REPRO D7`, suite `765 passed, 5 skipped` (the authoring count). `sensor_fault.json:28-35` is the SF-001 `none_present` GATING row, as cited.
(b) The new decisive test will fail on BASE because SF-009 has no `none_present` P0053 GATING row, so it scores 0.82 and wins over SF-007 (0.70).
(c) Independently derived expected value: with the R1 row, P0053 fails SF-009's GATING row, so SF-009 is not scored and SF-007 (0.65 + SUGGESTIVE P0053 = 0.70) is the winner; with P0131 and no P0053, SF-009 still scores 0.87 and wins. The test asserts exactly these winners and exclusions.
(d) No contradiction prevents implementation. One soft SCOPE finding under R3 (see Assumptions, and `T-AUD-871.blocker.json`).
(e) Teach-back: add one `none_present` GATING P0053 row and one description clause to SF-009, so SF-009 abstains when the heater DTC is present and SF-007 leads `sensor_fault`. The decisive check is the probe changing from `REPRO D7` to `NOREPRO D7`, plus a new test that fails on BASE and passes after the fix (P0053 at 0.1 V: SF-007 wins and SF-009 is not scored).

## Assumptions worked past

- R3 re-pin (soft SCOPE): `labs/comlab/registry/tests/test_t_aud_108_o2_dtc_ranking.py::test_o2_circuit_dtc_rows_exact` pins SF-009's `dtc_evidence` to exactly one row `({P0131, P0134}, any_match, SUGGESTIVE)`. That pin holds the pre-fix shape that R1 must change (no P0053 abstain row), so I treat it as a test that asserts the D7 defect. I re-pin it in a separate commit that names it. Settling command: `grep -n '"SF-009", {"P0131", "P0134"}' labs/comlab/registry/tests/test_t_aud_108_o2_dtc_ranking.py`.
- Verification step 2 has `timeout -k 10 600`, longer than the 5-minute command limit. The suite runs in about 8 s, so I run the literal command; it cannot reach the limit.
- "SF-007 leads `sensor_fault`" is tested as `winner_rule_id == "SF-007"` from the registry router (only sensor_fault rules score on this payload).

## Red gate (criterion 2)

New test on BASE (R1 not applied; this is the R2 mutant "revert R1"):
```
>       assert "SF-009" not in scored
E       AssertionError: assert 'SF-009' not in {'SF-007', 'SF-009'}
1 failed, 1 passed in 0.79s
```
The decisive case fails because SF-009 still fires on P0053 (the R1 reason). The guard passes on BASE, as allowed.

After R1, the full suite failed only on the predicted pin:
`FAILED tests\test_t_aud_108_o2_dtc_ranking.py::test_o2_circuit_dtc_rows_exact[SF-009-codes3-any_match-SUGGESTIVE]` (`1 failed, 766 passed, 5 skipped`). Re-pinned under R3 in a separate commit `cff818e7`.

## VERIFICATION GATE

```
# 1.
NOREPRO D7
# 2.
767 passed, 5 skipped in 7.28s
# 3.
# 4.   (before the commits; this row's lines plus parallel rows' lines)
 M apps/ui/app.py
 M labs/comlab/comlab/core/fault_atlas_router.py
 M labs/comlab/registry/rules/sensor_fault.json
 M labs/comlab/registry/tests/test_t_aud_108_o2_dtc_ranking.py
 M labs/gaslab/gaslab/rule_engine.py
?? apps/ui/tests/test_t_aud_780_d4.py
?? apps/wired/audit_tasks/progress_notes/T-AUD-871.blocker.json
?? apps/wired/audit_tasks/progress_notes/T-AUD-871.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-884.blocker.json
?? apps/wired/audit_tasks/progress_notes/T-AUD-884.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-888.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-890.md
?? labs/comlab/registry/tests/test_t_aud_776_d7.py
?? labs/comlab/tests/test_t_aud_671_d15.py
?? labs/gaslab/tests/test_t_aud_673_d17.py
```
Step 1: `REPRO D7` on BASE, `NOREPRO D7` after. Step 2: 765 on BASE + 2 new tests = 767 passed, 5 skipped, no `failed` or `error` (the re-pin moves the SF-009 case from one parametrized test to one new test: net 0). Step 4: after the commits, the final status in the RESULT shows no line for this row's files.

Python gates on touched files (`test_t_aud_776_d7.py`, `test_t_aud_108_o2_dtc_ranking.py`): `py_compile` ok; `ruff check`: All checks passed; `ruff check --select S`: only S101 (pytest `assert`, the idiom of every registry test); pyright: 0 errors in `test_t_aud_776_d7.py`; 1 pre-existing error at `test_t_aud_108_o2_dtc_ranking.py:30` (`dtc["freeze_frame"] = ...` in `_route`, a line this row did not change).

Verdict: CLEAN.

## CODE REVIEW

- Scope: `sensor_fault.json` diff is the one R1 row (copied from the `none_present` GATING form at `:28-35`) and one description clause in SF-009; no weight, ceiling or gate value changed. New test file per R2. Re-pin: one parametrize line removed and one exact two-row test added in `test_t_aud_108_o2_dtc_ranking.py`; no assertion weakened. The probe was not edited.
- Contracts / anti-orphan: no new field or key; the new row uses the existing `dtc_evidence` schema, which the registry evaluator reads (the suite and probe prove it is read: SF-009 is now gated out).
- Provenance: no new number. `wiki_ref` "DTC_VOCABULARY §4" matches the neighbour rows.
- Boundaries: no Python import change.
- Tests: no network; registry router only.
No finding.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck, implement, verify | 2026-12-15T22:57:57Z | 2026-12-15T23:01:34Z | 3.6 | ABSENT |
