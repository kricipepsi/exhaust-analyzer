# Result

## Status
completed

## Summary
I triaged logic-baseline slice S4 (25 keys) into `audit/logic_20261213/triage/S4.md` (BASE `1c834772`). The result is
22 FIX and 3 TWIN: T-AUD-776 D5 is a twin of S2's T-AUD-776 D4, and T-AUD-778 D2 and D3 are twins of T-AUD-778 D1.
There are 0 NOFIX. 24 probes print `REPRO`. T-AUD-678 D3 has no probe (its area row says `UNREPRODUCED`) and is
recorded `NOPROBE`. Six rows say `needs research prompt` in place of a domain number.

## Files changed
- `repo/audit/logic_20261213/triage/S4.md` (created, commit `cc6110bb`)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-785.md` (created, commit 2)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-785.md` (created, commit 2)

## Commands executed
- First action: `git status --porcelain && git branch --show-current && git rev-parse --short HEAD && grep -c '| S4 |' audit/LOGIC_BASELINE_20261213.md`. Output: the T-AUD-782 parallel files, `audit-T-AUD-fixes-20261211`, `1c834772`, `25`.
- Preconditions loop: `checked`, no MISSING.
- Verification step 1 before the edit: `FileNotFoundError ... triage/S4.md`.
- 25 probe runs: `C:/4DApp/.venv/Scripts/python.exe -X utf8 -B audit/logic_20261213/probes/T-AUD-<a>/<D>.py` (one loop; output in the note).
- Verification steps 1 and 2 after the edit; `git diff 1c834772 --stat`; `git show --stat cc6110bb`.

## Validation evidence
- Step 1: `keys 25 rows 25 missing [] extra [] dupes 0`. The previous failure (`FileNotFoundError` on `triage/S4.md`) is gone.
- Step 2, before commit 2: `?? apps/wired/audit_tasks/progress_notes/T-AUD-785.md` (this row; commit 2 includes it) and `?? apps/wired/audit_tasks/progress_notes/T-AUD-787.md` (parallel row T-AUD-787, left alone).
- Column check (a python one-liner): 25 rows, dispositions `FIX` 22 and `TWIN` 3, and every probe cell starts with `REPRO` or `NOPROBE`.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | Step 1 prints `keys 25 rows 25 missing [] extra [] dupes 0` |
| 2 | MET | Column check above; T-AUD-678 D3 probe cell is `NOPROBE (area row: UNREPRODUCED)`, because no probe file exists (`ls audit/logic_20261213/probes/T-AUD-678` gives D1 D2 D4 D5) |
| 3 | MET for this row's commits; see note | `git diff 1c834772 --stat` also lists T-AUD-782 paths (`apps/wired/audit_tasks/PROGRESS.md`, `progress_notes/T-AUD-782.md`, `results/RESULT_T-AUD-782.md`, `audit/logic_20261213/triage/S1.md`). They come from parallel commits `add57f3f` and `54ce5999`, which landed on the shared branch after BASE. This row's commits touch only its three Files-to-touch paths (`git show --stat cc6110bb` and commit 2). |

## Decisions the task did not specify
- T-AUD-678 D3 (no probe): disposition `FIX` with `needs research prompt`, not `NOFIX`. The defect is a fabricated year (`2000`) in code, visible at `decoder.py:414,456`, and its area row says the right value needs a source. The fix row is told to write the probe first.
- T-AUD-778 D1, D2 and D3: one root cause (the `vehicle_dna` derivation at `ingestion.py:552-571` is a partial copy of `_build_metadata`), so there is one FIX row with two twins.
- T-AUD-777 D1 and D2, and T-AUD-774 D2 and D8: the same defect pattern in two different modules gives separate FIX rows (R3 "one module").
- T-AUD-678 D4: I chose "downgrade the decode" over "DTCLab keeps the view", because the second would break the enforced CHARTER B2 row (`CHARTER.md:129`).
- T-AUD-774 D7: the lean λ value is not marked `needs research prompt`, because the repo already cites one (OBDLab `o2_normalizer.py:31-39`, λ 1.05 for 0.10-0.40 V, wiki §11.1).
- Ordering notes are in the rows: 776 D8 before 775 D7; 671 D11 (S2) with 774 D8; same-file rows serialised.

## Findings for Cowork (R5)
- Area row T-AUD-678 D3 cites `labs/vinlab/vinlab/overlay/switches.py:103`. The file has 33 lines, and the year rule is at `:27`.
- `labs/comlab/registry/corpus_meta.json` has a second tracked copy at `Vault/labs/comlab/registry/code/corpus_meta.json`. The 777 D1 fix row must say whether that copy moves too.

## Pre-existing changes preserved
- At start: ` M audit/logic_20261213/triage/S1.md` and `?? apps/wired/audit_tasks/progress_notes/T-AUD-782.md` (T-AUD-782, since committed by that row). At finish: `?? apps/wired/audit_tasks/progress_notes/T-AUD-787.md` (T-AUD-787). I did not touch or stage any of them.

## Rollback
`git -C C:/4DApp/repo revert <commit-2> cc6110bb` on `audit-T-AUD-fixes-20261211`. Docs only; nothing else depends on them.

## Remaining risks or uncertainties
- Tiers and the twin calls are my reading of R2 and R3. Cowork can re-cut any row before registering it.
- Six rows depend on research prompts (678 D3, 775 D4, 776 D6, 776 D8; 776 D7 and 777 D4 conditionally).

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 1c834772..HEAD   (taken before commit 2; commit 2 adds this file and the note)
cc6110bb docs(T-AUD-785): triage logic baseline slice S4 (25 keys: 22 FIX, 3 TWIN)
54ce5999 T-AUD-782: accept (ledger)
add57f3f docs(T-AUD-782): progress note, result, S1 review corrections
```
add57f3f and 54ce5999 belong to parallel row T-AUD-782; cc6110bb and commit 2 (`docs(T-AUD-785): progress note and result`) belong to this row.
