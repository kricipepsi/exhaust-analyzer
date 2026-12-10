# T-AUD-362 progress note

## Baseline (First action, 2026-12-10T00:57:15Z)
- `git status --porcelain`: empty. Branch `audit-T-AUD-362`. BASE = `e805dd59`.
- First action counts: `crosscheck_comlab.csv 230 CK0313 CK0314 CK0315 CK0316 CK0317 CK0318 CK0319`,
  `crosscheck_dtclab.csv 0`, `crosscheck_gaslab.csv 0`, `crosscheck_obdlab.csv 23`, `crosscheck_vinlab.csv 65` (P0, P1).
- Preconditions: `checked`, no `MISSING` line.
- Verification step 2 baseline: `CLAIMS OK group=comlab candidates 753 covered claims 807`; `gaslab 188/191`;
  `rest 406/447`; `vinlab 122/122`.
- Round trip: `csv.DictReader` + `csv.DictWriter(lineterminator='\n')` (the `read_csv`/`write_csv` of
  `resync_register.py`) reproduces all five crosscheck files byte for byte (LF, no CRLF). So R1 uses the csv module.

## Readiness
- (a) Starting state matches the task: clean tree, branch `audit-T-AUD-362`, P0 and P1 as pinned (commands above).
- (b) The new test fails on the base because the R2 and R3 behaviour does not exist (helpers absent: no crosscheck
  check in `check_code_claims.py`, no crosscheck update in `resync_register.py`). Failing lines recorded below.
- (c) Independent expected value: P0 total 230 + 23 + 65 = 318 changed `line` cells; I count changed cells after R1
  by a column-wise diff against BASE and compare.
- (d) No contradiction: every write is in `### Files to touch ###`; R1-R4 fix the choices.
- (e) Teach-back: set every crosscheck `line` to its claim's line (318 cells), make `resync_register.py --apply` keep
  it for code registers, and make `check_code_claims.py` report drift. Decisive checks: step 1 prints `0` everywhere
  with P1 kept, four `CLAIMS OK`, the new tests pass, and a clean tree.

## Assumptions worked past
- R2/R3 need importable units for a `tmp_path` test. I add one helper per script (`crosscheck_errors` in
  `check_code_claims.py`, `sync_crosscheck` in `resync_register.py`) that takes the folder as an argument; `main()`
  calls it with `HERE`.
- R3 error text gets the `ERROR ` prefix that every other error line of `check_code_claims.py` has (docstring: "one
  ERROR line per defect").

## Signatures
- `check_code_claims.crosscheck_errors(folder: Path, pre: str, by_id: dict[str, dict[str, str]]) -> list[str]`;
  raises nothing new.
- `resync_register.sync_crosscheck(folder: Path, new_line: dict[str, int], apply: bool) -> int` (rows changed);
  writes only files with a changed row, only when `apply`.

## Work log
1. Red gate on BASE code (new test file, before R2/R3):
   `E AttributeError: module 'check_code_claims' has no attribute 'crosscheck_errors'` (test line 24),
   `E AttributeError: module 'resync_register' has no attribute 'sync_crosscheck'` (test line 38); `2 failed`.
   A third test (fallback path, added later) calls `sync_crosscheck` too, so it also fails on BASE.
2. R1: csv module (round trip verified byte-identical). Rows changed: comlab 230, obdlab 23, vinlab 65, dtclab 0,
   gaslab 0. Column-wise diff vs BASE: `changed line cells 318 other cells 0`. Commit `fef53963`.
3. R3: `crosscheck_errors()` in `check_code_claims.py`, called in `main()` before the coverage loop. On the BASE
   crosscheck files (copies in `C:/4DApp/recheck/T-AUD-362/`) it reports comlab 230, rest 23, vinlab 65, gaslab 0
   (= P0), e.g. `ERROR crosscheck crosscheck_comlab.csv CK0002: line 166, claims line 165`.
4. R2: `sync_crosscheck()` in `resync_register.py`, called only for `*-code` registers with the re-keyed claims'
   new lines; summary line gains `crosscheck rows <n>`. It rewrites a file by the csv module when the round trip is
   byte-identical, else replaces only the `line` cell on the row's text line (`cell_span`). First fallback draft
   matched a re-rendered prefix and missed a quoted `"CK0003"` cell (StopIteration); replaced by matching parsed cells.
   Dry runs vs HEAD: `RESYNC <reg> base=HEAD moved 0 changed 0 gone 0 claims re-keyed 0 crosscheck rows 0 (dry run)`
   for comlab/gaslab/rest/vinlab-code and comlab-wiki.
5. Commit `72a238e1` (R2, R3, R4).

## VERIFICATION GATE
- step 1: `0` on all five lines; comlab line still lists `CK0313 CK0314 CK0315 CK0316 CK0317 CK0318 CK0319` (P1).
- step 2: `CLAIMS OK group=comlab candidates 753 covered claims 807`; `gaslab 188/191`; `rest 406/447`;
  `vinlab 122/122` (R3 active).
- step 3: `3 passed in 0.30s` (all failed on BASE).
- step 4: before commit 3 only this note was untracked; after commit 3 it is recorded in the RESULT.
- Criterion 4: `git diff e805dd59 --stat -- crosscheck_*.csv`: 318+/318-; column-wise: 318 `line` cells, 0 others.
- Previous decisive failure absent: step 1 no longer prints 230/23/65.
- py_compile OK; `ruff check` all passed; `ruff --select S`: S324/S603/S607 on unchanged sha1/subprocess lines
  (pre-existing), S101 on test asserts. pyright: 1 error `resync_register.py` `sys.stdout.reconfigure` on TextIO,
  pre-existing (same error at BASE line 73, checked on a BASE copy). Verdict: CLEAN-WITH-FINDINGS (pre-existing only).

## CODE REVIEW
- Scope: diff touches only the six authorised paths plus this note and the RESULT. No other crosscheck column, no
  facts file, no P1 row changed.
- `crosscheck_errors` read by `main()` and the test; `sync_crosscheck`, `render_csv`, `cell_span` read by `main()`/
  `sync_crosscheck` and the test (anti-orphan OK).
- Wiki/docs registers: guarded by `a.register.endswith("-code")`; they print `crosscheck rows 0`.
- Known limit: the fallback path matches a row by its parsed first cells on one text line; a crosscheck row whose
  first three cells span lines is not supported (none exist; the files round-trip, so the csv path runs today).

## Time
phase | start | end | minutes | context at end
---|---|---|---|---
implement + verify | 2026-12-10T00:57:15Z | 2026-12-10T01:00:30Z | 3.25 (from `date -u`) | ABSENT
