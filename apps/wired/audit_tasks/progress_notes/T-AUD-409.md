# T-AUD-409 progress note: MF-001 / MF-005 O2 floor survey

## Readiness

- (a) Starting state matches. `git status --porcelain` printed nothing; branch `audit-T-AUD-409`; HEAD
  `4aadbff3f115647799c6aa105dcb6b163f50d452`; `sed -n '26,29p;296,299p' labs/comlab/registry/rules/misfire.json`
  printed the P0 four lines twice. Preconditions loop printed `checked`, no `MISSING`.
- (b) No test to fail: Tier 2 read-only survey. The decisive "failure" is that the 1.5 % edge has no source quote
  (verdicts.csv:92, :98 PARTLY).
- (c) Independently derived: from the sources, CONFIRMED needs 1.5 above every healthy value and below every misfire
  value. S034:573 gives "Good O2 readings are typically in the 1 to 2% range" (contains 1.5) and S040:69 gives a
  post-catalyst misfire O2 of 0.44. So I expect CONFIRMED to fail and a FIX at a quoted value.
- (d) No contradiction or missing decision blocks the survey. R1-R4 decide every choice.
- (e) Teach-back: I write `surveys/T-AUD-409_mf_o2_floor.md` with sections Q1-Q5, each with `path:line` quotes or a
  command and its output, so Cowork can rule CK0514 and CK0528. The decisive check is Verification step 1 (five
  `## Q` headings) and step 2 (only the three write-scope paths in `git status`).

## Assumptions worked past

- S066 is an excerpt (sources/S066.md:5) and holds only line 7 ("about 2.5% O2"). The "about 5% O2 (4-cylinder)"
  value is in verdicts.csv:465 `source_value` only, not in the excerpt. I cite it as a verdicts.csv value, not as a
  S066 quote.
- The Q4 command is a script in `C:/4DApp/recheck/t409_q4.py` (throwaway location per AGENTS.md), run with
  `python -I`. It reads the CSV only. The script text is in the survey.
- The rule `o2` pid (misfire.json:26-31) names no sampling point (pre- or post-catalyst). I record this as OPEN in Q5,
  not as a blocker.

## Findings (pointer)

The survey is `apps/wired/audit_tasks/surveys/T-AUD-409_mf_o2_floor.md`. Q5 is not CONFIRMED: S034.md:573 (1-2 % good)
contains 1.5, and S040.md:69 (post-cat misfire 0.44 %) is below it. The FIX candidate is `o2 > 1.0` (S032.md:261-262,
S035.md:15). Three points are OPEN for Cowork: the S034 dispute, the sampling point, and cylinder-count scaling (CK0484).

Self-check: I re-ran grep on every cited line before the gate. Four cites were wrong (S040 165-166, S040 289-293,
S032 270, GAS_VOCABULARY path `labs/gaslab/docs/`), and I corrected them in the survey.

## VERIFICATION GATE

```
$ cd C:/4DApp/repo && grep -n "^## Q[1-5]" apps/wired/audit_tasks/surveys/T-AUD-409_mf_o2_floor.md
11:## Q1 Verdicts
28:## Q2 Healthy O2
49:## Q3 Misfire O2
71:## Q4 Corpus
118:## Q5 Proposal
$ git status --porcelain
?? apps/wired/audit_tasks/progress_notes/T-AUD-409.md
?? apps/wired/audit_tasks/surveys/T-AUD-409_mf_o2_floor.md
```

Step 1: five lines, `## Q1` to `## Q5`, as expected. Step 2: only write-scope paths (the RESULT is added after this
gate, and it is also in scope). There was no previous failure to look for: the survey file did not exist before.
HEAD is unchanged at `4aadbff3f115647799c6aa105dcb6b163f50d452` on `audit-T-AUD-409`. Nothing is committed.

## CODE REVIEW

No code, rule, test or register file changed (R3). The only changes are three new markdown files in the write scope.
The Q4 script is outside the clone, in `C:/4DApp/recheck/t409_q4.py`. It is read-only and runs with `python -I`.
Findings: none.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to verification gate | 2026-12-10T15:31:40Z | 2026-12-10T15:34:00Z | 2.3 (140 s, `date -d` difference) | ABSENT |

Note: the clock readings show 140 s between my first and last read. That is short for the work done, but I record the
clock as it read and do not estimate.
