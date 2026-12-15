# Result

## Status
completed

## Summary
`audit/logic_20261213/triage/S5.md` holds one row for each of the 25 S5 keys of `audit/LOGIC_BASELINE_20261213.md`:
19 `FIX`, 5 `TWIN`, 1 `NOFIX`. All 25 probes printed `REPRO` on BASE `1c834772`. Each FIX row has a title, files
(at most two modules), a pass line (probe `NOREPRO` and a regression test location) and a tier.

## Files changed
- `repo/audit/logic_20261213/triage/S5.md` (created, commit 1 `4548445a`)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-786.md` (created, commit 2)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-786.md` (created, commit 2)

## Commands executed
- First action: `git status --porcelain && git branch --show-current && git rev-parse --short HEAD && grep -c '| S5 |' audit/LOGIC_BASELINE_20261213.md`
  printed T-AUD-782's two files, `audit-T-AUD-fixes-20261211`, `1c834772`, `25`.
- Preconditions loop: `checked`, no `MISSING`.
- R1: `C:/4DApp/.venv/Scripts/python.exe -X utf8 -B audit/logic_20261213/probes/<area>/<D>.py` for each of the 25 keys
  (one loop, each under 5 s): 25 of 25 `REPRO`, exit 0.
- Verification step 1 before the edit: `FileNotFoundError` (no S5 file). After: see below.
- `git diff 1c834772 --stat`, `git show --stat 4548445a`, `git status --porcelain`.

## Validation evidence
- Step 1: `keys 25 rows 25 missing [] extra [] dupes 0` (exit 0). The previous failure, `FileNotFoundError` on
  `audit/logic_20261213/triage/S5.md`, is gone.
- Step 2 after commit 1: `?? apps/wired/audit_tasks/progress_notes/T-AUD-786.md` (mine, in commit 2) and
  `?? apps/wired/audit_tasks/progress_notes/T-AUD-787.md` (parallel row T-AUD-787, left alone). After commit 2 only the
  T-AUD-787 line remains (checked at the finish line).
- Row check (`collections.Counter` over the table): `FIX 19, TWIN 5, NOFIX 1`; probe column `REPRO 25`; every table
  line has 9 pipes (8 cells).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 prints `keys 25 rows 25 missing [] extra [] dupes 0`. |
| 2 | MET | Every row has `FIX`, `TWIN` or `NOFIX` and `REPRO` in the probe column (`Counter` above). |
| 3 | MET for this row's commits | `git show --stat 4548445a` lists only `audit/logic_20261213/triage/S5.md`; commit 2 holds only the note and this RESULT. The literal `git diff 1c834772 --stat` also lists files of T-AUD-782, T-AUD-785 and Cowork's ledger commits (`add57f3f`, `54ce5999`, `cc6110bb`, `b996492a`, `0b141bbf`). Those rows committed on the same branch during this session. See Decisions. |

## Decisions the task did not specify
- Criterion 3 read as "this row's commits touch only its paths". Reason: other rows and Cowork committed on the shared
  branch after BASE, and Verification step 2 allows parallel rows' files.
- A `TWIN` row is written only when the other slice's FIX row already lists the key. All five do (S1 673 D6, S1 674
  D2, S3 674 D1, S3 677 D4, S3 677 D5).
- T-AUD-671 D2: FIX for the fatal-gate flag only. `enable_delta_v2` and `enable_vpwr_gate` stay off per
  `labs/comlab/wiki/07_pipeline_stages.md:62-65` ("default-off at the seams"). For the same reason, T-AUD-774 D1 is
  NOFIX. Enabling the fatal gates in production changes public-app verdicts. That is an operator decision, recorded
  in the row.
- A FIX with a wire-or-retire choice (671 D13, 674 D15) gives both options. The probe accepts either option, and
  Cowork picks one.
- 673 D17: proposed behaviour (keep the generic window when the centred window inverts) uses no new number.

## Pre-existing changes preserved
- At start: ` M audit/logic_20261213/triage/S1.md` and `?? .../progress_notes/T-AUD-782.md` (T-AUD-782), later
  committed by that row. `?? .../progress_notes/T-AUD-787.md` (T-AUD-787) appeared during the session. None was staged
  or edited.

## Rollback
`git -C C:/4DApp/repo revert <commit 2> 4548445a` on `audit-T-AUD-fixes-20261211`. Both commits only create files.

## Remaining risks or uncertainties
- Findings for Cowork (R5, nothing edited):
  - `probes/T-AUD-774/D9.py` prints `NOREPRO` only if the code returns `11.6`. The code is right (`11.667` gives
    `11.7`) and the docstring is wrong. The probe must compare the docstring with the code.
  - `probes/T-AUD-676/D3.py` raises `AttributeError` if `_derive_horizon` is deleted. The S5 FIX row avoids that by
    calling it from `_build_fallback_vin_dna`.
  - `probes/T-AUD-774/D5.py` needs one bucket that evaluates both ΔTrim and Δgas. That needs a band decision (needs
    research prompt; `delta-relations/07:9` flags the conflict). If the bands stay apart, the probe must be revised.
  - The S1 FIX row for T-AUD-673 D6 names D16 as a twin, but its pass line names only `probes/T-AUD-673/D6.py`. Add
    `probes/T-AUD-673/D16.py` `NOREPRO`.
  - T-AUD-678 D5 is a wiki edit (`labs/vinlab/wiki/10_decode_scope_rules.md`). The area row rules the wiki stale, and
    a wiki change is its own decision.
- No area row was found wrong.

## Branch and log
```
audit-T-AUD-fixes-20261211
```
`git -C C:/4DApp/repo log --oneline 1c834772..HEAD` (before commit 2; commit 2 adds this RESULT and the note):
```
4548445a docs(T-AUD-786): logic triage slice S5 (25 keys: 19 FIX, 5 TWIN, 1 NOFIX)
0b141bbf T-AUD-785: accept (ledger)
b996492a docs(T-AUD-785): progress note and result
cc6110bb docs(T-AUD-785): triage logic baseline slice S4 (25 keys: 22 FIX, 3 TWIN)
54ce5999 T-AUD-782: accept (ledger)
add57f3f docs(T-AUD-782): progress note, result, S1 review corrections
```
`4548445a` and commit 2 are this row's. The others are T-AUD-782, T-AUD-785 and Cowork.
