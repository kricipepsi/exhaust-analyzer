# Result

## Status
completed

## Summary
Triaged the 25 S3 keys of `audit/LOGIC_BASELINE_20261213.md` into `audit/logic_20261213/triage/S3.md` (BASE
`bfe0e71b`): 24 `FIX`, 1 `TWIN` (T-AUD-674 D11 → T-AUD-674 D10), 0 `NOFIX`. All 25 probes print `REPRO` on BASE.
Three `FIX` rows also list a twin from slice S5: T-AUD-779 D1 (in T-AUD-674 D1), T-AUD-780 D6 (in T-AUD-677 D4) and
T-AUD-780 D3 (in T-AUD-677 D5). One row needs a ruling and a research prompt before it can be cut: T-AUD-678 D1 (the
VINLab wiki says LEGACY for no model year; CHARTER B2 says no silent LEGACY).

Tiers: tier 1 = T-AUD-674 D4, D6, D9, D10, D12, D16; T-AUD-675 D4, D5; T-AUD-676 D2; T-AUD-677 D1, D2, D4 (12);
tier 2 = T-AUD-674 D5, D7, D8, D13, D14; T-AUD-675 D1, D2; T-AUD-676 D1; T-AUD-677 D5; T-AUD-678 D2 (10);
tier 3 = T-AUD-674 D1, T-AUD-678 D1 (2). 12 + 10 + 2 = 24 `FIX` rows.

## Files changed
- `repo/audit/logic_20261213/triage/S3.md` (created, commit 1 `85075662`)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-784.md` (created, commit 2)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-784.md` (created, commit 2)

## Commands executed
- First action: `git status --porcelain && git branch --show-current && git rev-parse --short HEAD && grep -c '| S3 |' …` → ` M apps/wired/audit_tasks/DISPATCH.md`, `audit-T-AUD-fixes-20261211`, `bfe0e71b`, `25`.
- Preconditions loop → `checked`, no `MISSING`.
- 25 × `C:/4DApp/.venv/Scripts/python.exe -X utf8 -B audit/logic_20261213/probes/T-AUD-<area>/D<n>.py` → all `REPRO`, exit 0.
- `grep`/`sed -n` reads of the area rows, the baseline rows of other slices, and the cited source lines.
- Verification step 1 and step 2; `git show --stat 85075662`; `git diff bfe0e71b HEAD --stat`.

## Validation evidence
- Step 1 before: `FileNotFoundError: … 'audit/logic_20261213/triage/S3.md'`. After: `keys 25 rows 25 missing [] extra [] dupes 0` (exit 0).
- Disposition check (one-liner over the S3 rows): `rows 25 bad []`.
- Step 2 (`git status --porcelain`) after commit 1: ` M apps/wired/audit_tasks/DISPATCH.md`, `?? apps/wired/audit_tasks/progress_notes/T-AUD-782.md`, `?? …/T-AUD-783.md`, `?? …/T-AUD-784.md` (this row's note, committed in commit 2), `?? audit/logic_20261213/triage/S2.md` (parallel row T-AUD-783, since committed as `bf303f66`).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1: `keys 25 rows 25 missing [] extra [] dupes 0` |
| 2 | MET | Each row matches `FIX`/`TWIN <key>`/`NOFIX <reason>` then `REPRO`: `rows 25 bad []` |
| 3 | MET | This row's commits touch only Files-to-touch paths (`git show --stat 85075662` → `triage/S3.md`; commit 2 → note and RESULT). `git diff bfe0e71b --stat` also lists `triage/S2.md` (parallel commit `bf303f66` by T-AUD-783 on the same branch) and the pre-existing working-tree change to `DISPATCH.md`; neither is this row's. |

## Decisions the task did not specify
- Cross-slice twins: the S3 key is the `FIX` row and lists the S5 twin; the S5 row still records its own disposition. Reason: R2 allows twins in any slice, and the S3 row holds the fix's evidence.
- T-AUD-674 D11 is `TWIN` of D10 (one missing integral-number check in `pid_ingestion_validator.py`), not a separate `FIX`.
- T-AUD-674 D1 and D13 share the payload-assembly block; I gave the trim defaults at `:239-240` to D13 and noted that the two rows must run in sequence.
- Direct-call-only defects (T-AUD-675 D2, D5; T-AUD-676 D1, D2; T-AUD-677 D1) are `FIX`, not `NOFIX`: R2's `NOFIX` grounds do not include "unreachable from the UI".
- T-AUD-678 D2 is not a twin of T-AUD-678 D3 (S4): D3 is UNREPRODUCED and needs a domain source for the upstream sensor type; D2 has a repo-sourced fallback (`vref my_start`).
- Pass lines name the suite directory for the regression test, not a file name.

## Findings for Cowork
- T-AUD-678 D1 needs a ruling: wiki `labs/vinlab/wiki/10_decode_scope_rules.md:222` versus CHARTER B2 (`CHARTER.md:131`), then a research prompt for the replacement horizon.
- T-AUD-676 D1 needs an error-code ruling for the gas abort (reuse `OBD_INPUT_OUT_OF_RANGE` or a new gas code).
- No wrong area row found.

## Pre-existing changes preserved
- ` M apps/wired/audit_tasks/DISPATCH.md` (present before the first command; not staged, not edited).
- Parallel rows: `progress_notes/T-AUD-782.md`, `progress_notes/T-AUD-783.md`, `triage/S2.md` and commit `bf303f66` (T-AUD-783). Not touched.

## Rollback
`git -C C:/4DApp/repo revert <commit 2> 85075662` on `audit-T-AUD-fixes-20261211` (docs only; no code, rule, probe or baseline changed).

## Remaining risks or uncertainties
- Twin judgements are by reading, not by a fix: a fix row can still find two root causes in one key (for example T-AUD-674 D13's two halves).
- Tier calls are estimates; T-AUD-674 D1 is tier 3 because three `OBDLivePayload` fields change type and every reader must be checked.

## Branch and log
At the time of writing (commit 2 is the commit that holds this file):
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline bfe0e71b..HEAD
bf303f66 docs(T-AUD-783): triage logic baseline slice S2
85075662 docs(T-AUD-784): logic triage slice S3 (25 keys: 24 FIX, 1 TWIN)
```
`bf303f66` is the parallel row T-AUD-783's commit, not this row's.
