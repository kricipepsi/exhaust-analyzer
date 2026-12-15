# T-AUD-877 progress note

Row T-AUD-877 (defect T-AUD-777 D4). Branch `audit-T-AUD-fixes-20261211`. BASE `3c6739e7`.

## Baseline (BASE 3c6739e7)

First action: `git status --porcelain` empty; branch `audit-T-AUD-fixes-20261211`; HEAD `3c6739e7`.
Preconditions: `checked`, no `MISSING` line.

```
# 1. probe
REPRO D4 11/11 rows with no measurement expect state='named_fault' conf=0.65-0.90 vs no named-fault expectation on blank inputs
# 2. registry suite
763 passed, 5 skipped in 4.60s
# 3. checkout of case_library.html: no output
# 4. git status --porcelain: no output
```

## Readers of build_new_case / synthesize_new_cases

Command: `grep -rn --include=*.py "synthesize_new_cases\|build_new_case" labs/comlab` (the unfiltered grep also hits
generated graph artefacts under `labs/comlab/registry/graph/v2_code/`: not code, not readers).

| reader | reads the three fields? |
|---|---|
| `build_corpus.py:395` `synthesize_new_cases` calls `build_new_case` | no: appends the row |
| `build_corpus.py:504` `main()` calls `synthesize_new_cases` | passes rows to `build_new_metas` (reads `case_id`, `expected_top_fault_family` only, `:403-404`) and to `csv.DictWriter.writerows` (`:520`), which writes `""` as an empty cell. No failure on blank. |

No reader fails on a blank, so no stop (b). The curated CSV is not regenerated (R1), so the harness and case library
readers of `corpus_curated.csv` see no change from this row.

## Readiness

- (a) Starting state matches: clean status, named branch, BASE `3c6739e7`; `build_corpus.py:375-377` hold
  `named_fault`, `0.65`, `0.90` as R1 cites; probe REPRO and suite `763 passed, 5 skipped` as the task states.
- (b) The new test fails on BASE because `build_new_case` writes `expected_state="named_fault"` and bounds
  `0.65`/`0.90` on rows with no measured input (failure line recorded below after the red run).
- (c) Independent expected value: `NEW_FAMILIES` (`:153-171`) gives 4+4+3 = 11 rows, all with blank measured
  inputs; after R1 each must have `expected_state == ""`, `expected_confidence_min == ""`,
  `expected_confidence_max == ""`. This agrees with the probe's `11/11` count.
- (d) No contradiction prevents implementation. One soft note below (Verification step 2 timeout).
- (e) Teach-back: `build_new_case` must write blanks, not `named_fault`/`0.65`/`0.90`, for the three expectation
  fields of NEW- placeholder rows, with a comment that a blank means no expectation until the case is authored. The
  decisive check is the probe printing `NOREPRO D4` and the new test `test_t_aud_777_d4.py` failing on BASE and
  passing after.

## Assumptions worked past

- Verification step 2 states `timeout -k 10 600`, above the 5-minute command limit. The suite runs in about 5 s, so I
  ran it with `timeout -k 10 280` (same command otherwise). The pass count is not affected.
- Signatures unchanged: `build_new_case(case_id: str, family: str, description: str, idx: int) -> dict`,
  `synthesize_new_cases() -> list[dict]`; no new exception. Approach chosen: write `""` in place (R1). Rejected:
  dropping the keys (the row must keep every `MASTER_CSV_COLUMNS` column for `DictWriter`).

## Red gate (BASE, before R1)

`pytest -q tests/test_t_aud_777_d4.py` (from `labs/comlab/registry`): `test_placeholder_rows_have_no_expectation`
FAILED with
`AssertionError: NEW-vacuum_leak-01` / `{'expected_state': 'named_fault'} != {'expected_state': ''}`,
`{'expected_confidence_min': '0.65'} != ''`, `{'expected_confidence_max': '0.90'} != ''`. This is the R1 reason.
The guard `test_placeholder_identity_unchanged` passed on BASE (allowed). This BASE run is also the R2 mutant (revert
R1 → the decisive case fails).

## VERIFICATION GATE

| # | check | result |
|---|---|---|
| V1 | probe `T-AUD-777/D4.py` | `NOREPRO D4` (base `REPRO D4 11/11 ...`) |
| V2 | registry suite | `765 passed, 5 skipped in 4.50s` (base 763 passed + 2 new, 0 failed, 0 error) |
| V3 | `git checkout -- .../case_library.html` | no output |
| V4 | `git status --porcelain` after commit 1 | only `??` progress notes: T-AUD-877 (this row, commit 2), T-AUD-879.md, T-AUD-883.md, T-AUD-883.blocker.json (parallel rows, left alone) |
| G1 | `py_compile`, `ruff check` on both files | compiled; `All checks passed!` |
| G1s | `ruff check --select S` | 6 × S101 (`assert`) in the test file only; the sibling `test_t_aud_777_d1_d3.py` gives 7 × S101 on the same pattern; pytest asserts, not a finding |
| G2 | pyright 1.1.410 | `0 errors, 0 warnings, 0 informations` |
| R3 | re-pins | none needed: no existing test asserts the defect (`grep -n "named_fault\|0.65\|0.90\|synthesize" tests/test_build_corpus.py tests/test_t_aud_777_d1_d3.py`: only curated-CSV NEW- prefix checks) |

Verdict: CLEAN.

## CODE REVIEW

- Scope: diff is 3 changed lines plus 1 comment line in `build_new_case` (`:375-378`) and one new test file. No other edit.
  `corpus_curated.csv` not regenerated (R1).
- Contracts: no new field, key or function in production code; nothing to orphan.
- Provenance: two uncited numbers (`0.65`, `0.90`) removed; no number added.
- Boundaries: no cross-lab import. Tests: no network; `MASTER_CSV_COLUMNS` set with `monkeypatch`, so it does not leak
  to other tests.
- Verdict: CLEAN.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → commit 1 | 2026-12-15T15:23:37Z | 2026-12-15T15:25:27Z | 1.8 (computed with python) | ABSENT |
| note, RESULT → commit 2 | 2026-12-15T15:25:27Z | 2026-12-15T15:26:01Z | 0.6 (computed with python) | ABSENT |
