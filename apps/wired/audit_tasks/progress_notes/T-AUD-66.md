# T-AUD-66 — Fix plan G3 sourcing (idle CO and NOx no-fault gates)

## Readiness challenge
- (a) Starting state matches task: `git branch --show-current` prints `agy/T-AUD-66` (expected per `C:\4DApp\.agy\T-AUD-66.go.txt` in this worktree), `git status --porcelain` is empty, `apps/wired/audit_tasks/codeaudit/sourcing/G3.csv` is absent, `q1.json`, `q2.json`, and `q3.json` are present in `C:/4DApp/recheck/.firecrawl/aud66`, and preconditions printed `checked`.
- (b) Test fails for intended reason: `sourcing/G3.csv` does not yet exist, so `sourcing_check.py --sheet sourcing/G3.csv --pairs P048 P062 P063 --sources C:/4DApp/recheck/.firecrawl/aud66` cannot open the sheet until it is created.
- (c) Independently derived decisive expected value compared with test: `sourcing_check.py` requires header `pair_id,sourced_value,unit,condition,url,quote,source_file,verdict,note`, all 3 pairs (`P048`, `P062`, `P063`), empty `quote` and non-empty `note` for `UNSOURCED` rows, and prints the verdict-count line `{'UNSOURCED': 3}` followed by `SOURCING OK sourcing/G3.csv rows 3`.
- (d) No contradiction or missing decision prevents implementation: `q1.json`, `q2.json`, and `q3.json` were inspected; no non-excluded source states a healthy warm-idle reading with a working catalyst for CO or NOx (`dipetane.com` and `motoringchronicle.com` in `q2.json` give only NCT/MOT inspection pass limits, `azdeq.gov` and `mbs.id.au` in `q3.json` give no healthy idle CO/NOx figures, and `scribd.com` in `q1.json` has only garbled OCR / loaded I/M 1,000 ppm NOx), so per R4 all three pairs are `UNSOURCED`.
- (e) Teach-back: Create `apps/wired/audit_tasks/codeaudit/sourcing/G3.csv` (UTF-8, `\n` line endings via Python `csv`) recording `UNSOURCED` verdicts and explanatory notes for `P048`, `P062`, and `P063`. The decisive check is `sourcing_check.py` printing the verdict counts and `SOURCING OK sourcing/G3.csv rows 3` with `mismatch_triage.csv` and `labs/` untouched (`0` diff).

## Assumptions worked past
- Worktree branch is `agy/T-AUD-66` instead of `fix/T-AUD-66` as instructed in `C:\4DApp\.agy\T-AUD-66.go.txt` (Cowork promotes to `fix/T-AUD-66` later).
- No git commit/push/switch/checkout will be run per `C:\4DApp\.agy\T-AUD-66.go.txt`.

## Sourcing summary (G3)

| pair | wiki value | code value | sourced value | condition | verdict | url |
|---|---|---|---|---|---|---|
| P048 | 0.1 – 0.3 % vol | ≤ 0.05 % vol | — | idle, warm, working cat | UNSOURCED | — |
| P062 | < 100 ppm | 50.0 ppm | — | idle, warm, working cat (NF-002) | UNSOURCED | — |
| P063 | < 100 ppm | ≤ 50.0 ppm | — | idle, warm, working cat (NF-001) | UNSOURCED | — |

- **P048**: No result in `$SRC` states what a healthy warm engine with a working catalyst reads for tailpipe CO at idle (`dipetane.com` and `motoringchronicle.com` in `q2.json` give only NCT/MOT inspection pass limits of 0.3% / 0.5% low idle and 0.2% / 0.3% fast/high idle, `q1.json` has only quiz/social/garbled OCR `scribd.com`, and `q3.json` `azdeq.gov` and `mbs.id.au` give no healthy idle CO figure), so per R4 the verdict is `UNSOURCED`.
- **P062**: No non-excluded result in `$SRC` states what a healthy warm engine with a working catalyst reads for tailpipe NOx at idle in ppm (`q1.json` `scribd.com` `Exam-123` mentions only a 1,000 ppm loaded-driving enhanced I/M roller pass limit), so per R4 the verdict is `UNSOURCED`.
- **P063**: No non-excluded result in `$SRC` states what a healthy warm engine with a working catalyst reads for tailpipe NOx at idle in ppm for NF-001 (same `$SRC` coverage as P062), so per R4 the verdict is `UNSOURCED`.

## VERIFICATION GATE
- Step 1 (`sourcing_check.py --sheet sourcing/G3.csv --pairs P048 P062 P063 --sources C:/4DApp/recheck/.firecrawl/aud66`): PASS — printed `{'UNSOURCED': 3}` and `SOURCING OK sourcing/G3.csv rows 3` with exit code `0`.
- Step 2 (`git diff --name-only -- apps/wired/audit_tasks/codeaudit/mismatch_triage.csv labs` line count and `git status --porcelain`): PASS — printed `0`; only the in-scope files (`sourcing/G3.csv`, `progress_notes/T-AUD-66.md`, `results/RESULT_T-AUD-66.md`) are untracked/created.

## CODE REVIEW
- Checked `apps/wired/audit_tasks/codeaudit/sourcing/G3.csv` against R1-R5: UTF-8, `\n` line endings written with Python's `csv` module, exact 9-column header, all 3 G3 pairs (`P048`, `P062`, `P063`) present once each, `UNSOURCED` rows have empty `quote`, `url`, `source_file` and explanatory `note` stating what is missing; inspection pass limits in `q2.json` were not used as healthy readings per R4.
- Checked `mismatch_triage.csv`, `sourcing_check.py`, `$SRC`, and `labs/` are unmodified.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement & verify | 2026-12-06T15:19:53Z | 2026-12-06T15:21:04Z | 1.18 | ABSENT |
