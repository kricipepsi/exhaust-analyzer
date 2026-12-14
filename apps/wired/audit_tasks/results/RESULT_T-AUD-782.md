# Result

T-AUD-782 · logic triage, slice S1 · branch `audit-T-AUD-fixes-20261211` · BASE `bfe0e71b`

## Status
completed

## Summary
`audit/logic_20261213/triage/S1.md` gives each of the 25 S1 keys in `audit/LOGIC_BASELINE_20261213.md` one
disposition. All 25 probes ran once and all print `REPRO`. All 25 keys are `FIX` rows: 12 tier 1, 12 tier 2 and 1 tier
3 (T-AUD-673 D1, the ungated `VVT_FAILURE` catch-all). No two S1 keys share a root cause. Three keys in other slices
are named as twins in the S1 FIX row they share:
- T-AUD-775 D1 (S2) → T-AUD-672 D6. S2's own row says `TWIN T-AUD-672 D6`, so the two slices agree.
- T-AUD-673 D16 (S5) → T-AUD-673 D6.
- T-AUD-779 D2 (S5) → T-AUD-674 D2.

One row carries `needs research prompt` (R4): T-AUD-674 D3, the narrowband upper voltage bound. The repo gives 1.0,
1.275 and 1.5 V, with no primary source.

## Files changed
- `audit/logic_20261213/triage/S1.md` (CREATE; commit 1 `92bba2da`, review corrections in commit 2)
- `apps/wired/audit_tasks/progress_notes/T-AUD-782.md` (CREATE; commit 2)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-782.md` (CREATE; commit 2)

## Commands executed
- First action: `git status --porcelain && git branch --show-current && git rev-parse --short HEAD && grep -c '| S1 |' …`
  → ` M apps/wired/audit_tasks/DISPATCH.md` / `audit-T-AUD-fixes-20261211` / `bfe0e71b` / `25`.
- Preconditions → `checked`, no `MISSING`.
- Verification step 1 at baseline → `FileNotFoundError … triage/S1.md` (the expected failure).
- 25 probes: `timeout -k 5 60 C:/4DApp/.venv/Scripts/python.exe -X utf8 -B audit/logic_20261213/probes/T-AUD-<a>/<D>.py`
  with `PYTHONDONTWRITEBYTECODE=1` → 25 × `REPRO`, exit 0.
- Source reads: `sed -n`/`grep -n` on every cited anchor (router, aggregator, perception_contradiction, shim, gaslab
  rule_engine/brettschneider/resolution/ontology, obdlab validator/normalizer/payload, ingestion schema).
- Verification step 1 (after commit 1 and again after the corrections) and step 2.

## Validation evidence
```
$ timeout -k 5 60 $PY -X utf8 -I -B -c "…Verification step 1…"
keys 25 rows 25 missing [] extra [] dupes 0
$ cell check (8 cells; disposition word; REPRO/NOREPRO; FIX rows complete)
rows 25 bad []
$ tier/disposition count
Counter({'1': 12, '2': 12, '3': 1}) Counter({'FIX': 25}) 1   # last = rows with "needs research prompt"
$ git status --porcelain   (before commit 2)
 M audit/logic_20261213/triage/S1.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-782.md
(+ this RESULT file)
```
Expected success: `keys 25 rows 25 missing [] extra [] dupes 0`, as printed. The previous decisive failure, the
`FileNotFoundError` on `triage/S1.md`, is gone.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 prints `keys 25 rows 25 missing [] extra [] dupes 0`. |
| 2 | MET | Cell check `rows 25 bad []`. Every row has `FIX` and `REPRO: …`. |
| 3 | MET for this row's commits; the literal command also lists parallel-row paths | `git show --stat 92bba2da` lists only `audit/logic_20261213/triage/S1.md`. Commit 2 adds only the note, this RESULT and the S1.md corrections. `git diff bfe0e71b --stat` also lists files from T-AUD-783/784 and Cowork's ledger/DISPATCH commits, which landed on the shared branch after BASE (see Remaining risks). |

## Decisions the task did not specify
- A twin in another slice gets no row in S1.md, because Step 1 would count it as `extra`. It is named in the `note`
  column of the S1 FIX row, and its pass line includes that twin's probe.
- T-AUD-779 D2 (schema requires `fuel_system_status`) counts as the same root cause as T-AUD-674 D2: removing the
  fabricated `CL` cannot pass without the schema change. The fix row touches two modules, within R3.
- Interacting fixes with different root causes stay separate rows, and the `note` gives the order:
  - 672 D1 changes 671 D4's probe input, so 671 D4's pass line is a router-level test.
  - 673 D4 changes 673 D5's probe input, so 673 D5's test uses an invalid sample whose λ stays near 1.0.
  - 672 D6 and 672 D7 must land as one invalid-sample policy.
  - 673 D8 lands before 673 D7.
- 672 D8 (70 → 75 °C) is not a `needs research prompt` row. 75 °C is cited in the repo (OBDLab
  `analytics_preconditions.py:36`, `comlab/wiki/04_horizon_eras.md:97,120`).
- 673 D3: the proposed normaliser is the ontology's own full-envelope widths, so no new number.
- The three review corrections to S1.md go into commit 2, not into an amended commit 1.

## Pre-existing changes preserved
- `apps/wired/audit_tasks/DISPATCH.md` was modified at baseline. I did not touch it. Cowork committed it during the
  session (`5673f44c T-AUD-784: accept (ledger); DISPATCH.md regenerated`).
- Parallel rows T-AUD-783 (S2) and T-AUD-784 (S3) committed on the same branch. I did not touch their files.

## Rollback
On `audit-T-AUD-fixes-20261211`: `git revert <commit 2> 92bba2da`. That removes only this row's three files. No code
was changed.

## Remaining risks or uncertainties
- **Criterion 3 conflicts with the shared branch.** `git diff $BASE --stat` cannot list only this row's paths when
  parallel rows and Cowork's ledger commits land after BASE, and Verification step 2 expects those rows. I checked
  scope per commit instead.
- **The construct ruling on 673 D1** changes verdicts on pinned trace P1 (`era3_014`). The traces must be rebuilt
  after it.
- **Wrong area rows: none found.** One wording note for Cowork: T-AUD-674 D3's area row cites `OBDLab_KG_Wiki.md §11.1`
  as a source for rejecting out-of-range volts, but §11.1 gives only the 0.1-0.9 V zone mapping, which §6.7 clamps as
  STUCK. The reject bound has no primary source in the repo, so the row is marked `needs research prompt`.
- **The probes ran once each (R1).** A REPRO is one observation per key at this tip, not a stability check.
- Time: 2026-12-14T11:45:15Z → 2026-12-14T11:51:38Z, 6.4 min of 35 expected. Context: ABSENT (no meter).

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline bfe0e71b..HEAD   (before commit 2)
1c834772 T-AUD-783: accept (ledger)
5673f44c T-AUD-784: accept (ledger); DISPATCH.md regenerated
92bba2da docs(T-AUD-782): triage logic-audit slice S1 (25 keys)
452cb6cb docs(T-AUD-783): progress note and result for slice S2 triage
a84817b0 docs(T-AUD-784): progress note and RESULT for slice S3 triage
bf303f66 docs(T-AUD-783): triage logic baseline slice S2
85075662 docs(T-AUD-784): logic triage slice S3 (25 keys: 24 FIX, 1 TWIN)
```
This row's commits: `92bba2da`, plus commit 2 (`docs(T-AUD-782): progress note, result, S1 review corrections`),
whose sha is reported in the hand-back message.
