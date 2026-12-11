# T-AUD-561 progress note — Brettschneider OPEN routes survey

## Readiness challenge

(a) Starting state matches task: `git status --porcelain` printed no line; branch `audit-T-AUD-fixes-20261211`;
    BASE `a64858f6`; `contracts.py:25` `HC_FACTOR: float = 0.0006` (PT); the Table B filter printed the 9 P0 ids
    `CASE-045 CASE-048 CSV-117 EXP-N005 EXP-N014 EXP-N023 MECH-005 case_008 case_044`. Preconditions printed
    `checked` and no `MISSING` line.
(b) Test fails for intended reason: survey row, no red test. The 9 cases fail `fault_family` in run
    `v7/runs/20261212_000202` (Verification step 1); step 2 would print `0` per id before the survey exists.
(c) Independent decisive value: the case reading → λ_chem by the probe (`C:/4DApp/recheck/T-AUD-561/probe.py`)
    matches Table B "λ new" for all 9 rows (for example CASE-045 0.98186 vs 0.9819, case_044 0.94229 vs 0.9423).
    Each class is then decided by the rule rows the probe evaluates on the live payload, not by Table B's cell.
(d) No contradiction or missing decision prevents implementation.
(e) Teach-back: write `surveys/T-AUD-561_open_routes.md` with one `## <id>` section per P0 case giving the reading,
    expected labels, current verdict, the deciding `file.py::function` and condition, the label's source, an R2 class,
    plus R3 fix rows that name files, source line, cases fixed and cases moved. The decisive check is Verification
    step 2 (each id followed by `1`) and `git diff a64858f6 --stat` showing only the survey, this note and the RESULT.

## Assumptions worked past

- A1. `fault_code` can never PASS for these rows: the oracle holds taxonomy codes (`ERR-SF-005`) and the verdict
  holds registry rule ids (`MF-001`); `v7/run_suite.py::score_case` compares them literally (line 158). The survey
  therefore decides each class on `fault_family`, and records the code mismatch per case. Reviewer can recheck from
  the cited line; no data at risk.
- A2. "Cases it could move" in R3 is measured, not estimated: a read-only monkeypatch harness
  (`C:/4DApp/recheck/T-AUD-561/variants.py`) re-runs all 293 accuracy cases per proposal and lists every
  `fault_family` flip against run `20261212_000202`. The harness at no patch (`V0`) prints 0 flips, so it
  reproduces the suite.
- A3. The cases' `source_ref` file `cases/cases_petrol_master_v5.csv` is not in the clone
  (`git ls-files | grep -i cases_petrol_master_v5` printed nothing). The source of each expected label is therefore
  the row's own `oracle_source_ref`, `library_conclusion` and `viability_note`; the master row is `ABSENT`.
- A4. Where the T-AUD-532 Table B cell is wrong, the survey corrects it and says so (R1).

## Bounded debugging

- First bank-2 what-if (`V4`, adding `longft2`/`shrtft2` to `_PID_DISPATCH`) flipped 0 cases. Frame: the sanitized
  `obd_live_data` has no `longft2`/`shrtft2`/`engine_rpm` key (printed key list). Invariant: the shim reads only
  what `composition.py::_run_obdlab` mirrors. Hypothesis: inject the row's bank-2 trims at `_build_observation`.
  Result: `V4` then flips `case_008` only. Same cause makes `V2` (rpm live-first) inert.
- Parallel rows committed on the task branch after BASE (`git log a64858f6..HEAD`: T-AUD-548, T-AUD-564, T-AUD-541
  23:05Z, T-AUD-534 23:15Z). The step-1 run `20261212_000202` started 23:02:02Z on BASE code (the 23:02Z commits
  touch no code). Re-run `20261212_001607` on `efb6f79f` agrees on all accuracy cases (0 differences in dimensions,
  fault code, confidence). Probe and `V*` runs ended before 23:13:47Z (first T-AUD-534 file mtime).
- Criterion 3 cannot hold literally: `git diff a64858f6 --stat` now lists the parallel rows' committed files. Chosen
  reading: this row's own commit (`git show --stat HEAD`) lists only the three files, and
  `git diff a64858f6 --stat -- <three paths>` lists only them. SOFT: the reviewer can check it from the commit.

## VERIFICATION GATE

| step | command | expected | observed |
|---|---|---|---|
| 1 | `(cd apps/wired && PYTHONDONTWRITEBYTECODE=1 timeout -k 10 600 $PY -B v7/run_suite.py 2>&1 \| grep -A8 "PER-DIMENSION FAILURE COUNTS")` | counts block | `fault_family 86, fault_code 149, state 7, confidence 111, perception_gap 67, demotion_note_contains 5` (run `20261212_000202`; re-run `20261212_001607` identical). Reported in the survey header. |
| 2 | `for c in …; do grep -c "^## .*$c" …T-AUD-561_open_routes.md …` | each id then `1` | all 9 ids `1` (before: file absent, so `0`/error per id) |
| 3 | `git status --porcelain` | only this row's 3 files before commit, nothing after | before commit: `?? …progress_notes/T-AUD-561.md`, `?? …surveys/T-AUD-561_open_routes.md` (+ RESULT), plus parallel row `?? apps/wired/audit_tasks/progress_notes/T-AUD-534.md` (left alone). After: see RESULT. |

## CODE REVIEW

- No code changed. The survey's every rule row, score and line number was read from the probe output or with
  `grep -n` at the cited line (re-checked: `mechanical_wear.json:131`, `OilburnCases.md:735-736`,
  `integration_shim.py:1027-1033`, `:740`, `:1080`, `:1221`, `fault_atlas_router.py:143`).
- Every λ_chem in the survey matches Table B "λ new" to 4 places (readiness (c)).
- Proposal flips are measured by `variants.py` (V0 control 0 flips); data proposals P3–P6 are marked `Not run`.
- Findings: none open.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → finish | 2026-12-11T23:01:45Z | 2026-12-11T23:16:54Z | 15.2 | ABSENT (no context meter in this session) |
