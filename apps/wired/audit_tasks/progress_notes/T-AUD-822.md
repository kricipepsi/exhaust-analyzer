# T-AUD-822 progress note

## Baseline (BASE = 2327b7f4, branch audit-T-AUD-fixes-20261211)

First action: `git status --porcelain` empty; branch `audit-T-AUD-fixes-20261211`; `git rev-parse --short HEAD` = `2327b7f4`.
Preconditions: `checked`, no `MISSING` line.

Verification on BASE:
- Step 1: `REPRO D9 P0310+mil_flashing severity='WARNING_DEGRADED_PERFORMANCE' vs 'CRITICAL_IMMEDIATE_STOP' (same as P0301)`
- Step 2: `1161 passed, 5 skipped in 12.69s` (task expects 1150; see Assumptions worked past)
- Step 3: after the first action, files of a parallel row appeared: ` M labs/gaslab/gaslab/rule_engine.py`,
  `?? apps/wired/audit_tasks/progress_notes/T-AUD-805.md`, `?? labs/gaslab/tests/unit/test_t_aud_673_d3_specificity_normalised.py`.
  These are not this row's files. I leave them alone.

Target: `labs/comlab/comlab/core/fault_atlas_router.py:37` `_P030X_RE = re.compile(r"^P030[0-9]$")`; sole reader line 289
(`_apply_cat_override`, `has_p030x = any(_P030X_RE.match(code) for code in dtc.confirmed_dtcs)`). Signature unchanged:
module-level `re.Pattern[str]`; `.match` returns `Match | None`; no exception.

## Readiness challenge
(a) Starting state matches: clean status, branch and BASE as expected; probe D9 REPRO as expected. Suite count differs (1161 vs 1150): soft, recorded.
(b) The new test fails on BASE because P0310 and P0312 do not match `^P030[0-9]$` (failure lines below).
(c) Derived expected values: P0300, P0309, P0310, P0312 match; P0313, P0320 do not (wiki MISFIRE_HISTORY = P0300-P0312, tag_discriminator.yaml:43). Test asserts the same.
(d) No contradiction or missing decision prevents implementation.
(e) Teach-back: change `_P030X_RE` so it matches P0300-P0312 and nothing above, so a flashing MIL with P0310-P0312 forces CRITICAL_IMMEDIATE_STOP. The decisive check is probe D9 printing `NOREPRO D9`, with the new regex test green and the `P03\d\d` mutant red on P0320.

## Assumptions worked past
- Suite base count: the task says `1150 passed, 5 skipped`; BASE measures `1161 passed, 5 skipped`. Earlier rows on the
  branch (for example T-AUD-821 `test_t_aud_671_d8_vpwr_rail.py`) added tests after the spec measured its count. I use the
  measured 1161 as the base. Recorded as a soft STATE-MISMATCH in `T-AUD-822.blocker.json`.
- Approach: `^P03(?:0[0-9]|1[0-2])$`. Rejected: `^P03[01][0-9]$` (matches P0313-P0319, breaks R1).
- Shared branch: Cowork commits a7d46e01, 4f4a0152, 9be2bdb3, 51eedac1 (PROGRESS.md, DISPATCH.md, T-AUD-810 task and
  correction) landed after BASE. So `git diff 2327b7f4 --stat` lists them as well. This row's commit 8f1fd7f7 changes only
  the two in-scope paths (`git show --stat 8f1fd7f7`).

## Red gate (new test on BASE)
`pytest tests/unit/test_t_aud_671_d9_p031x_regex.py` on BASE:
- `FAILED tests/unit/test_t_aud_671_d9_p031x_regex.py::test_misfire_codes_match[P0310]`
- `FAILED tests/unit/test_t_aud_671_d9_p031x_regex.py::test_misfire_codes_match[P0312]`
- `2 failed, 4 passed` (reason: `^P030[0-9]$` cannot match P031x, as R2 names).

Mutant `^P03\d\d$` (applied, run, then reverted with `git restore`):
- `FAILED ...::test_out_of_range_codes_do_not_match[P0313]`, `FAILED ...::test_out_of_range_codes_do_not_match[P0320]`, `2 failed, 4 passed`.
- Incident: my first mutant attempt used sed, which dropped the backslashes (`P03dd`). That run was invalid and I discarded it.
  Its `git restore -s HEAD` also reverted the fix. I re-applied the fix with an asserted one-occurrence replace and
  confirmed it with `git diff`.

## VERIFICATION GATE
| step | command | output | verdict |
|---|---|---|---|
| 1 | `$PY -X utf8 -I -B audit/logic_20261213/probes/T-AUD-671/D9.py \| tail -1` | `NOREPRO D9 P0310='CRITICAL_IMMEDIATE_STOP' P0301='CRITICAL_IMMEDIATE_STOP'` | PASS |
| 2 | `(cd labs/comlab && pytest -p no:cacheprovider -q) \| tail -1` | `1167 passed, 5 skipped in 12.95s` (= 1161 base + 6 new; no failed, no error) | PASS |
| 3 | `git status --porcelain` | after commit 1: only `?? .../T-AUD-822.md`, `?? .../T-AUD-822.blocker.json` (mine, commit 2) and parallel-row files `T-AUD-805.md`, `T-AUD-810.md`, `T-AUD-810.blocker.json` | PASS |
| gate 1 | `py_compile -W error`, `ruff check` on both files | `compile-ok`, `All checks passed!` | PASS |
| gate 1 S | `ruff check --select S` | 2× S101 `assert` in the test file. This is the pytest idiom; sibling `test_t_aud_671_d8_vpwr_rail.py` gives `Found 9 errors` with the same rule | PASS (convention) |
| gate 2 | `py -m pyright --pythonpath ... <both files>` | `0 errors, 0 warnings, 0 informations` | PASS |
| gate 3 | deployed-layout `from wired import diagnose` | `import ok` | PASS |
| gate 7 | `audit/tools/isolation.py` | `violations: 0` | PASS |
| gate 5 | `audit/tools/baseline.sh` | NOT RUN: not in the task's Verification; the comlab suite (the only suite that covers the touched file) ran in step 2 | NOT RUN |

Verdict: CLEAN.

## CODE REVIEW
- Scope: diff of 8f1fd7f7 = line 37 of `fault_atlas_router.py` (`_P030X_RE` only) + the new test file. No other line changed.
- Contracts: no new field, key or function. The regex keeps its name and its only reader (`_apply_cat_override`, line 289). Anti-orphan: not applicable.
- Provenance: the existing `# lld: §6.4 ...; wiki 07 §RULE_CAT_OVERRIDE` citation is kept. The range P0300-P0312 is the wiki MISFIRE_HISTORY range (`tag_discriminator.yaml:43`).
- Boundaries: no import change. Tests: pure unit, no network.
- Boundary cases: P0313-P0319 and P0320+ do not match (`1[0-2]` only); P030 and P03100 do not match (`^...$` anchors kept).
- Out of scope respected: `has_catalyst` gate untouched (T-AUD-823); no probe edited.
Findings: none blocking.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to finish | 2026-12-14T23:10:35Z | 2026-12-14T23:13:54Z | 3 | ABSENT |
