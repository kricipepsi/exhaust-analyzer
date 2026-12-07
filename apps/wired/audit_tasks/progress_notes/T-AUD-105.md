# T-AUD-105 progress note — SF-003 split: stuck rich (SF-003) / stuck lean (SF-009)

## Readiness
- (a) Starting state matches: `git branch --show-current` = `fix/T-AUD-105`; `git status --porcelain` empty; `rehearsal` printed. HEAD 055e991, base `fix/T-AUD-104` = 029ceac. Preconditions printed `checked`, no `MISSING`.
- (b) The new test fails for the intended reason on the base: run from `labs/comlab` against `C:/4DApp/recheck/T-AUD-105/test_t_aud_105_o2_gate_runtime.py` → `2 failed, 3 passed` (`SF-003-0.86-0.85` and `SF-009-0.19-0.2`, both at the "rule in scored" assertion, line 38). Equals P1.
- (c) Independent decisive value: `_gating_passes` needs every GATING row; with one row each, SF-003 `gt 0.85` scores at 0.86 and not at 0.85; SF-009 `lt 0.2` scores at 0.19 and not at 0.20 (strict); 0.45 V passes neither, so case_039 leaves passes_cases (20 → 19 distinct). Rule count 84 → 85, delta gates 14 → 16 (SF-009 adds two `lambda_perception_delta` rows). Matches the test and P2.
- (d) No contradiction: R4 lists exactly the eight files of `### Files to touch ###`; the edits are fixed by `rehearsal.patch`.
- (e) Teach-back: Split SF-003 into a stuck-rich rule (gt 0.85, P0132/P0134, case_026) and a new stuck-lean SF-009 (lt 0.2, P0131/P0134, case_025), and restate the count pins. The decisive check is the new runtime test passing (5 passed) with the four suites at P2, the corpus unchanged, and the diff equal to `rehearsal.patch`.

## Assumptions worked past
- none
- SOFT (count wording): criterion 3 and R4 speak of "the eight files of R4"; R4 lists seven code paths (sensor_fault.json, the new test, test_sensor_fault_rules.py, test_integration_shim.py, test_t_aud_24k_sf_perception_delta.py, composition.py, ingestion.py). The eighth/ninth `### Files to touch ###` rows are this note and the RESULT. Chosen reading: commit 29a39b0 holds all seven R4 code files; the note and RESULT go in a second `docs(T-AUD-105)` commit (the T-AUD-61 precedent, e9ae900), after which `git status --porcelain` is empty. Reviewer can verify with `git show --stat 29a39b0`.

## Work
- `$PY -I C:/4DApp/recheck/T-AUD-105/split_sf003.py labs/comlab/registry/rules/sensor_fault.json` → `ok`.
- Copied `C:/4DApp/recheck/T-AUD-105/test_t_aud_105_o2_gate_runtime.py` unchanged (`cmp` exit 0).
- The five remaining R4 edits (three test pins, two comments) were applied with `git apply --exclude=labs/comlab/registry/rules/sensor_fault.json C:/4DApp/recheck/T-AUD-105/rehearsal.patch` (in-place, LF kept: `git ls-files --eol` shows `i/lf w/lf`).
- Commit `29a39b0` on `fix/T-AUD-105`.

## VERIFICATION GATE
| step | command | expected | got |
|---|---|---|---|
| 1 | comlab `registry/tests`, then `tests`; case_library.html restored | `515 passed, 5 skipped`; `614 passed` | `515 passed, 5 skipped in 2.17s`; `614 passed in 11.00s` |
| 2 | `apps/wired/tests`; obdlab `tests` | `193 passed`; `401 passed, 2 skipped` | `193 passed in 8.23s`; `401 passed, 2 skipped in 1.01s` |
| 3 | verdicts.py → after.json; corpus_delta.py | `changed 0 of 314`, `family accuracy 224 of 314 (before 224)`, `gained 0 lost 0` | identical three lines |
| 4 | `git diff fix/T-AUD-104 HEAD -- labs apps/wired/wired ':!…runtime.py' \| diff - rehearsal.patch \| grep …` | no output | no output (grep rc 1; full `diff` also empty) |
| cmp | new test vs Cowork's copy | no output | no output, rc 0 |
| new test alone | `registry/tests/test_t_aud_105_o2_gate_runtime.py` | 5 passed | `5 passed in 0.33s` (base: `2 failed, 3 passed`) |
Absence of the previous decisive failure: `SF-003-0.86-0.85` and `SF-009-0.19-0.2` no longer fail.

## CODE REVIEW
- `py -m ruff check` on the six .py files: `All checks passed!`.
- `py -m ruff check --select S` on the new test: 3 × S101 (`assert` in pytest tests), the suite-wide norm (test_sensor_fault_rules.py: 45). No other finding.
- Diff equals Cowork's rehearsal byte-for-byte in the gated paths; SF-009 is appended last, ids unique in the file (test_exactly_nine_rules and the id-set test pass).
- pyright: NOT RUN (task does not require it; diff is JSON, test pins and comments, plus Cowork's test copied verbatim).

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → finish | 2026-12-06T11:04:07Z | 2026-12-06T11:06:14Z | 2.1 (computed with python from the two `date -u` reads) | ABSENT |
