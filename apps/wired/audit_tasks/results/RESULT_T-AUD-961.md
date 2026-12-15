# Result

T-AUD-961 — re-audit of slice S04 (28 v6 cases, YAML-PDF_HI_005 .. CSV-118) under SPEC (g).

## Status
completed

## Summary
I re-derived all 28 verdicts from a fresh source search (ids, description phrases, fault ids, and a numeric scan of
each case's HC/CO/CO2/O2 set), the step-1 checks, the GASLab wiki, and the SPEC (c), (d) and (g) rulings. Verdicts:
**0 VIABLE, 0 FIX, 28 DROP**, the same as T-AUD-941. No case has a case document that decides its expected fields, and
no (g) ruling supplies one. R-IDLE and R-WIKI need a case document. R-STATE removes no DROP reason that a verdict used.
For CSV-105..108, R-OBD-PARTIAL now gives DROP. These cases have one origin document, an uncited assistant transcript,
and it decides their fault by an OBD misfire counter that v6 has no column for. S04.md was rewritten: a new header
paragraph and new CSV-105..108 reasons (commit `541dd5e6`). The YAML-PDF_HI_005/010 reasons now cite the Healthy Engine
card (`bc7fca6a`; Decisions 5). S04.csv was rewritten header-only and is byte-identical (no diff).

## Files changed
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S04.md` (commit 1 `541dd5e6`, follow-up `bc7fca6a`)
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S04.csv` (rewritten, byte-identical: no git change)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-961.md` (commit 2)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-961.md` (commit 2)

## Commands executed
- First action and preconditions, as in the task: no status line, branch `audit-T-AUD-fixes-20261211`, BASE `bbef9067`, `checked`.
- Verification steps 1-4 at base, after commit 1 and after `bc7fca6a` (see Validation evidence).
- `grep -rlF --exclude='*.csv*' --exclude='*.db' --exclude-dir='.venv*'` over the three D:/4DLab roots for ids,
  phrases and fault ids (progress note, Search).
- `C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/T-AUD-961/scan.py <28 ids> <W>` with W = 12, 4, 1 (numeric scan).
- A python one-liner that compared each `rulings` cell with SPEC (d): 28 `OK`.
- `git commit -m … -- <paths>` (pathspec) for commit 1 and commit 2.

## Validation evidence
- Step 1: 28 check lines (YAML-PDF_HI_005 .. CSV-118), then `28`.
- Step 2: `verdicts 28/28 missing 0 dup 0 extra 0`, `csv bad 0`, exit 0.
- Step 3: `0`, `exit 0` (header-only S04.csv).
- Step 4: after commit 1, only `?? apps/wired/audit_tasks/progress_notes/T-AUD-961.md`. After commit 2: see the
  branch/log block below. No parallel-row line was present at any time.
- The previous decisive failure is absent: no id is missing, duplicated or extra, and no CSV row has a DROP verdict.

## Criteria
| # | criterion | status | evidence |
|---|---|---|---|
| 1 | Every Verification step prints the after-state it names | MET | steps 1-4 above |
| 2 | This row's commits touch only paths in `### Files to touch ###` | MET | `git show --stat 541dd5e6 bc7fca6a`: S04.md only; commit 2: note and RESULT only |

## Decisions the task did not specify
1. `CE/diagnosingecu fault.md` (not mapped in SPEC (f)) is classed `own-wiki-derived`. It is an assistant transcript,
   and its 10 URLs are software sites, none automotive. Its rules `TIM_001`/`GST_001` are treated as concept sources,
   not case documents. Reason: they state no case values.
2. Same gas under another fault label (EXT-237 vs CSV-108) is a contradiction, not a source.
3. I kept the 22 unchanged reason texts of T-AUD-941 word for word after I re-checked their cited values. Reason: the
   task says to keep a verdict that (g) does not change, and the evidence still holds.
4. Verdict counts in the S04.md header and here come from the table (`grep -c ' DROP '` = 28).
5. YAML-PDF_HI_005 stays DROP even though its gases meet the primary Healthy Engine card logic
   (`cases_petrol.html:554`). The logic is on `low_idle.*`, and `DtcDoc2_prepped.md:197-199` calls the PDF_HI series
   high-idle (2500 rpm) profiles. No document holds its value set, and the accepted S03 verdicts YAML-PDF_HI_001/002
   are DROP on this basis. If Cowork rules that the card alone decides a row's gases, the case becomes a FIX
   (`expected_state` → `no_fault` by R-STATE; source `cases_petrol.html:554`, primary-cited; band 0.0-0.35 kept).

## Findings
- **EXT-237 contradicts itself** (`D:/4DLab/ARCHIVE/2026-06-06_v2restructure/casesextra/additionalcases.cvs:38`): its
  note says "gas misfire visible but ECU misfire counter=0", but its idle gas is HC 6, CO 0.04, CO2 15.5, O2 0.1. That
  is clean gas, the exact v6 CSV-108 (ghost misfire) reading. This matters for slice S07 (EXT-237). Not fixed (D:/ is
  read-only, out of scope).
- **CSV-105..108 test an OBD counter that v6 cannot carry.** Their origin rules (`diagnosingecu fault.md:851-869`,
  `:930-949`) decide by `misfire_count_total`, and v6 has no such column. A v7 ECU-blind or ghost-misfire case needs a
  misfire-count input (a SPEC (a) decision for Cowork) and a primary-cited source.
- No `wiki-dispute` (R-WIKI) case in S04.

## Pre-existing changes preserved
None existed at BASE (`git status --porcelain` was empty). No parallel slice-row files appeared during the session.

## Rollback
`git -C C:/4DApp/repo revert <commit-2> 541dd5e6` on the task branch, or `git restore --source=bbef9067
apps/wired/audit_tasks/testcsv_v7/slices/S04.md` for the verdict file only.

## Remaining risks or uncertainties
- The search is text-based over md/txt/html/cvs/yaml/json. PDFs were not text-searched. Their `.md`/`.txt` twins
  (`High Idle Gas Readings for Faults.*`) were covered, and T-AUD-941 scanned them for the YAML-PDF values.
- Elapsed time: from the clock readings in the note's `## Time`. Context use: ABSENT (no readout).

## Branch and log
```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C C:/4DApp/repo log --oneline bbef9067..HEAD
bc7fca6a audit(T-AUD-961): S04 HI_005/HI_010 reasons checked against the Healthy Engine card (DROP kept)
541dd5e6 audit(T-AUD-961): S04 re-audit under SPEC (g): 28 DROP kept, CSV-105..108 reasons cite the transcript rules and R-OBD-PARTIAL
1d4f0925 T-AUD-958 accepted: S02 re-audit 0/1/27
cee9efea docs(T-AUD-958): RESULT branch and log lines
66c120e4 docs(T-AUD-958): S02 re-audit progress note and RESULT
32512ebf T-AUD-959 accepted: S03 re-audit 0/4/24 (duplicates of S01 noted for assembly)
366c4c88 docs(T-AUD-959): S03 re-audit progress note and RESULT
5e4ac021 audit(T-AUD-958): S02 re-audit under SPEC (g): 0 VIABLE, 1 FIX (YAML-TC1 gas-only healthy), 27 DROP
a4abb415 audit(T-AUD-959): S03 re-audit under SPEC (g): 0 VIABLE, 4 FIX (YAML-CSV1/5 gas-only healthy, YAML-CSV81/83 SAMPLE_INVALID), 24 DROP
(+ commit 2, which adds this RESULT and the note: its sha cannot be written inside itself; `git log -3` shows it)
This row's commits are 541dd5e6, bc7fca6a and commit 2. The other lines in bbef9067..HEAD are T-AUD-958/959 and
Cowork commits made on the shared branch during this session. They touch S02/S03, their notes and RESULTs and
PROGRESS.md, and not SPEC.md, check_case.py, check_slice.py or S04 (`git diff --quiet bbef9067 1d4f0925 -- <those>`
exit 0).
```
