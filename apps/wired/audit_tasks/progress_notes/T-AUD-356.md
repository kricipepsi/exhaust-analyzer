# T-AUD-356 progress note — MW-007 O2-by-cylinder survey

Read-only survey, tier 2. Branch `audit-T-AUD-356`, HEAD `a0369f3c`.

## Readiness

- (a) Starting state matches: First action printed no `git status` line, branch `audit-T-AUD-356`, and the P0
  (`mechanical_wear.json:295-297`), P1 (`composition.py:437`) and P2 (`ingestion.py:153`) lines verbatim.
  Preconditions printed `checked` and no `MISSING` line.
- (b) No test to fail: this is a read-only survey. The "red" state is the missing survey file; Verification step 1
  prints nothing before the write.
- (c) Decisive expected value, derived independently from S040 (`sources/S040.md:236-239`, `:262-263`): the gate
  `0.5 + 21/n` gives 4.0 at n = 6, equal to the P0 value, so CSV-120 (6-cyl, `o2 = 3.5`) keeps the O2 leg true.
- (d) No contradiction prevents the survey. One soft finding: S066's excerpt does not hold the "V8" or "4-cyl about
  5 %" words (see Assumptions).
- (e) Teach-back: the deliverable is a survey note with sections Q1-Q6 that tells Cowork where the cylinder count
  comes from, how it reaches the shim, which rows read `o2`, what the corpus holds, and a cited gate design. The
  decisive check is `grep -n "^## Q[1-6]"` printing six headings and `git status --porcelain` showing only the three
  write-scope paths.

## Assumptions worked past

- S066 (`labs/gaslab/audit_tasks/wikiaudit/sources/S066.md:7`) holds only `der misfire would spew about 2.5% O2`.
  The "V8" label and the "4-cylinder about 5 %" value are in the verdict's value column
  (`verdicts.csv:465`), not in a verbatim quote. SOFT: I anchor the formula on S040 (verbatim) and cite S066 through
  `verdicts.csv:465` as a consistency check only. A reviewer can re-check against the local copy L0147.
- Survey 347's line numbers moved: it cites `composition.py:431` for the `or 4` default; it is now `:437` (P1).
  Its claim "no displacement reaches the rule engine" no longer holds (T-AUD-393 added it). I re-cite the current
  lines and do not re-trace.
- "Measured" for a cylinder count: I treat a decoder count `> 0` with confidence not `NONE` as known, including the
  heuristic count. The heuristic has no flag in `VinDNA`; I record this as a decision for Cowork in Q1/Q5.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to readiness | 2026-12-10T15:04:10Z | 2026-12-10T15:07:18Z | 3 | ABSENT |
| survey write to finish | 2026-12-10T15:07:18Z | 2026-12-10T15:08:58Z | 2 | ABSENT |

Total 5 minutes by the clock (`date -u +%FT%TZ` at First action and finish); stop rule 55 min not reached. The clock
readings look short for the work done; they are recorded as read, not estimated.

## VERIFICATION GATE

```
$ grep -n "^## Q[1-6]" apps/wired/audit_tasks/surveys/T-AUD-356_mw007_o2_cylinders.md
11:## Q1 Source and unknown
61:## Q2 Path to the rule
84:## Q3 Consumers
114:## Q4 Corpus
169:## Q5 Design
228:## Q6 Tests and register
$ git status --porcelain
?? apps/wired/audit_tasks/progress_notes/T-AUD-356.md
?? apps/wired/audit_tasks/surveys/T-AUD-356_mw007_o2_cylinders.md
```
Step 1: six headings Q1-Q6 (expected). Step 2: only write-scope paths (the RESULT is written after this run).
Previous failure (survey file absent, step 1 empty) is gone. Repo-wide gates: none (no code change).

## CODE REVIEW

No code, rule, test or register file changed (R3). Scripts ran with `python -I` from `C:/4DApp/recheck/T-AUD-356/`
and with `PYTHONDONTWRITEBYTECODE=1` where they import labs; `git status --porcelain` shows no file outside scope.
Citations spot-checked after writing: S040 table line corrected from `:66` to `:66-67`.
