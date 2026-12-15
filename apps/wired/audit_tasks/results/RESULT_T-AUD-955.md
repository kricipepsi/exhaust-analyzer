# Result

## Status
completed

## Summary
I audited the 26 candidate cases of slice S18. The sources are FF-30 .. FF-45 and FF-APP1..3 from
`D:/4DLab/library/cases/FFFT$06.md`, GDM-1..8 from `Gas Lab  DTC Code Matching (1).md` (both `primary-cited`) and
FFDS-1 from `FF+$06DS.md` (`own-wiki-derived`). **Verdict counts: 0 VIABLE, 0 FIX, 26 DROP.** `S18.csv` holds the
v6 + SPEC (a) header only.

No card gives a gas reading or a live OBD frame. A scratch draft of every card value that has a v7 column prints
`ABSENT` on all nine checks for all 26 rows (0 `FAIL`). The verdicts rest on these reasons, defined in the
`S18.md` header:
- **M6** (FF-30 .. FF-45, 14 cards): the deciding evidence is a Mode $06 value against its limit. No column holds
  it, and the card gives no other input. FF-33 is also a cold-start measurement. FF-41 (grille shutter) is not an
  engine fault.
- **App cases** (FF-APP1..3): each gives a DTC and at most two freeze-frame values. The deciding Mode $06 delta has
  no column. FF-APP1 leaves "mechanical or electrical" open. FF-APP2's formula mixes % and bar. In FF-APP3, the
  inputs point lean, but the card's verdict is "healed".
- **R** (GDM-1..8): ranges, not a reading, and the gas statements cite `gas_lab_wiki.md` (our own wiki) as [4].
  Picking an in-range value would invent an input. GDM-5, 6 and 7 give no number at all.
- **FFDS-1**: freeze frame only (load 75, rpm 2600, ECT 92, STFT +2, P0304). The card concludes "ignition or
  compression" and leaves the top fault undecided. With no gas, no misfire leaf can be named.

## Files changed
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S18.md` (created; commit 1 `2486d4d6`)
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S18.csv` (created, header only, byte-identical to `S16.csv`;
  commit 1 `2486d4d6`)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-955.md` (created; commit 2)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-955.blocker.json` (created, soft-only record authorised by the
  header; commit 2)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-955.md` (this file; commit 2)

Scratch, outside the clone: `C:/4DApp/recheck/T-AUD-955/{make_draft.py,draft.csv,check.txt,rulings.txt}`.

## Commands executed
- First action: `git status --porcelain && git branch --show-current && git rev-parse --short HEAD` →
  `?? apps/wired/audit_tasks/progress_notes/T-AUD-954.md` (parallel S17 row), `audit-T-AUD-fixes-20261211`,
  `2c98d011` (BASE).
- Preconditions loop → `checked`, no `MISSING`/`EXISTS`.
- `check_slice.py 18` at base → `S18.md missing`, exit 1.
- Sources: `sed -n` on `FFFT$06.md:296-430, 515-570`, `FF+$06DS.md` (93 lines), `Gas Lab  DTC Code Matching (1).md:21-175`.
  `grep -rl --exclude='*.csv*'` over `D:/4DLab/TestSuite`, `D:/4DLab/library` and `casesextra` found extra copies in
  `DTCcase2.md` (FF-APP3), `casesextra/Vol4.md` and `TestSuite/DTC/DtcDoc_prepped.md` (GDM text, same ranges).
- Wiki/ontology: `grep -n` on `05_fault_atlas_part_a.md`, `06a`, `06b` and `gas_lab_ontology.yaml:135-146`.
- `make_draft.py` → `draft.csv`; `check_case.py draft.csv` (exit 0, 26 rows, 234 × `ABSENT`);
  `gen_case_table.py draft.csv` (exit 0; triggers 841, 932, 811 on every row, plus 822 on FF-APP1 and FFDS-1).
- Verification steps 1-4 (below); `git add` + `git commit -- <paths>` for each commit.

## Validation evidence
```
# 1.
candidate slice: check_case runs on S18.csv in step 3
# 2.
verdicts 26/26 missing 0 dup 0 extra 0
csv bad 0
exit 0
# 3.
0
exit 0
# 4.  (final run after commit 2: see "Remaining risks" for the exact lines)
```
Base failure `S18.md missing` (step 2) is gone. Step 3 prints `0` because `S18.csv` holds only the header (F1).

## Criteria
| # | criterion | status | evidence |
|---|---|---|---|
| 1 | Every Verification step prints the after-state it names | MET | Steps 1-3 above. Step 3 prints `0` / `exit 0` in place of "no output" (soft F1, blocker JSON). Step 4: no line for this row's files after commit 2. |
| 2 | This row's commits touch only paths in `### Files to touch ###` | MET | `git show --stat 2486d4d6` lists `S18.md`, `S18.csv`. Commit 2 lists the note, the blocker record (header-authorised) and this RESULT. |

## Decisions the task did not specify
- GDM ranges are not readings. I wrote no in-range values, because they would be author-invented inputs (R5 "from
  the document values").
- I read works-cited [4] `gas_lab_wiki.md` as circular evidence, though SPEC (f) classes the file `primary-cited`.
- `rulings` of each DROP line are the `gen_case_table.py` triggers on the scratch draft row (S14/S16/S17 precedent).
- I wrote `S18.csv` header-only (copy of `S16.csv`, CRLF). F1 is the soft finding in the blocker record.
- A freeze frame is never a live frame (R-IDLE: "`ff_rpm` is never used"). FFDS-1's freeze-frame values do not fill
  `rpm`/`ect`.

## Findings
- `FFFT$06.md:550` FF-APP2: `ΔLoad = 1.0 bar Max − 0.85 bar Engine Load` subtracts a load percentage from a
  pressure: a unit error.
- `FFFT$06.md:413` FF-43: duplicated word "Acceleration Acceleration".
- `FFFT$06.md:354` FF-33 is a cold-start measurement (secondary-air pump "on cold start").
- `Gas Lab  DTC Code Matching (1).md:160` works-cited [4] is `gas_lab_wiki.md`. Every GDM gas value rests on our
  own wiki, so the file's `primary-cited` class in SPEC (f) overstates these profiles.
- No `wiki-dispute`: every GDM range that has a wiki band overlaps it (05:123-136, 06a:144).

## Pre-existing changes preserved
- `apps/wired/audit_tasks/progress_notes/T-AUD-954.md` was untracked at start. The S17 row later committed it
  (`98c7043e`).
- ` M apps/wired/audit_tasks/testcsv_v7/slices/S01.csv` and `?? apps/wired/audit_tasks/progress_notes/T-AUD-957.md`
  appeared during this row. They belong to another parallel row. I did not stage or edit them, and the pathspec
  commits leave them out.

## Rollback
On `audit-T-AUD-fixes-20261211`: `git revert <commit 2> 2486d4d6` (both commits only create files).

## Remaining risks or uncertainties
- Step 3's wording issue (F1) repeats in this task file. Cowork's commit `0febe8e1` fixed it for 958, 959 and 961.
- A later source with point gas readings for the GDM profiles would reopen GDM-1..4 and 8.
- Minutes in `## Time` come from the clock as read (`date -u`). The whole row took under 10 minutes by that clock.

## Finish line (after commit 2 `c9f23ef3`)

```
$ git status --porcelain
?? apps/wired/audit_tasks/progress_notes/T-AUD-957.md
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 2c98d011..HEAD
c9f23ef3 docs(T-AUD-955): S18 progress note, blocker record and RESULT
e97fb0e0 audit(T-AUD-957): S01 re-audit under SPEC (g): 0 VIABLE, 4 FIX (CSV-001/005 gas-only healthy, CSV-081/083 SAMPLE_INVALID), 24 DROP
2486d4d6 audit(T-AUD-955): S18 viability verdicts (0 VIABLE, 0 FIX, 26 DROP) and header-only CSV
0febe8e1 T-AUD-954 accepted: S17 0/0/27; B87 step-3 wording fixed in 958, 959, 961
eca35c2d docs(T-AUD-954): RESULT branch and log lines
98c7043e docs(T-AUD-954): S17 progress note, blocker record and RESULT
bac57f31 audit(T-AUD-954): S17 viability verdicts (0 VIABLE, 0 FIX, 27 DROP)
```

Step 4 shows no line for this row's files. The `T-AUD-957.md` line belongs to the parallel S01 re-audit row, which committed its `S01.csv` change as `e97fb0e0` during this row. This row's commits are `2486d4d6`, `c9f23ef3` and the docs commit that adds this section. The other commits in the range belong to the S17 row (T-AUD-954), Cowork's acceptance commit `0febe8e1` and T-AUD-957.
