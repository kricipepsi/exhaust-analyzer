# Result

## Status
completed

## Summary
Appended 278 rows (OD0638-OD0915) to `labaudit/obdlab_docs_claims.csv`. They cover all 230 non-auto candidates
C0686-C0978, all in `docs/OBD_VOCABULARY.md`: 92 NON_DOMAIN rows and 186 domain claims. Of the domain claims, 25 link
to OW, 67 to other wiki registers (W 26, CW 17, TW 24), 0 to RK and 13 to earlier OD rows. 19 are flagged `suspect`
and 65 are unlinked. The suspect table is in the progress note. The main findings: trim PID range ±127 vs OW0019/20
(−100…+99.22); total_trim ±254 vs CW0079 (±200); ve_pct 0–200 vs CW0082 (0–100); COMLab horizon years vs
CW0161-0163; and the §14/§15 gas targets vs the GASLab wiki and its FIX_ closings (W0176, W0197).

Branch: `fix/T-AUD-161`
`git -C repo log --oneline 9c433a02..HEAD`:
```
3b00afc2 audit(T-AUD-161): OBDLab docs claim register C0686-C0978 (OD0638-OD0915)
```

## Files changed
- `repo/apps/wired/audit_tasks/labaudit/obdlab_docs_claims.csv` (APPEND, +278 lines, committed 3b00afc2)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-161.md` (CREATE, uncommitted; Cowork commits)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-161.md` (CREATE, uncommitted)
- Outside the clone, not in Files to touch: two scratch files written before impl_guard refused further scratch
  writes. They are `C:/4DApp/recheck/t161_cands.txt` (a dump of the candidate lines) and `C:/4DApp/recheck/t161/s.py`
  (a broken search helper, never run successfully). I left them in place for Cowork to archive or delete.

## Commands executed
- First action and Preconditions (baseline: `fix/T-AUD-161`, clean, 638 lines, `checked`).
- Inline `python -c` / stdin searches over the OW, W, CW, TW, NW, SW, VW and RK (labs/obdlab) registers, the
  earlier OD rows and `wiki_claims_closing.csv`.
- Five stdin append scripts (csv module, UTF-8, LF), then `register.py check` and step 2 per Verification.
- `git add <claims file>`, then `git commit` (3b00afc2).

## Validation evidence
```
classes ANALYSER_SPEC=24 DIAGNOSTIC_THRESHOLD=114 INTERNAL_PARAMETER=307 LEGAL_LIMIT=10 NON_DOMAIN=338 PHYSICAL_CONSTANT=70 RULE_OF_THUMB=15 TYPICAL_RANGE=37
suspect 74
CLAIMS OK obdlab/docs range C0686-C0978 candidates 230 covered claims 915
0 0
```
Before the append, the 230 in-range candidates were uncovered (0 OBD_VOCABULARY rows). That failure is now absent.
After the commit, `git status --porcelain` lists only the note (and this RESULT).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 prints the `classes` and `suspect 74` lines, then P2 `CLAIMS OK obdlab/docs range C0686-C0978 candidates 230 covered claims 915`, with no ERROR |
| 2 | MET | step 2 prints `0 0` |
| 3 | MET | the note has the step 1 lines, the link counts (OW 25 / other wiki 67 / RK 0 / suspect 19 / unlinked 65, plus OD 13) and the full suspect table (19 rows) |

## Decisions the task did not specify
See the progress note under "Decisions the task did not specify". In short:
- SAE PID encoding ranges are unlinked from the app sensor bounds (R4). Trim PID ranges are flagged, following
  OD0109/OD0602.
- C0840 equals the W1128 closing value, so it is linked to W1128 with no suspect.
- `same_as` chains are followed to the root even when the root's quantity name differs (TW0158, TW0195).
- The §14 third column is "Without cat".
- Procedure values and EVAP orifices are classed `LEGAL_LIMIT`.
- To avoid a shell parsing problem, two condition texts are paraphrased: `Mode 02` and `abs(...)`.

## Pre-existing changes preserved
The tree was clean at the start. Rows OD0001-OD0637 are unchanged (diff: 0 deleted lines).

## Rollback
`git -C repo reset --hard 9c433a02` on `fix/T-AUD-161` only (or `git revert 3b00afc2`). Delete the two uncommitted
files.

## Remaining risks or uncertainties
- Link judgement on near-equal comparators: W0173 `≤ 35` vs doc `< 35`; W0326 `> 0.08` vs doc `≥ 0.08`;
  CW0089 `>±25` vs `≈ ±25` / `-25`.
- TW0359 is an orifice for model years 1996–1999, but the doc row is the Mode 06 small-leak TID.
- Unlinked claims (65) may have wiki equivalents under other wording. The search was by keyword, not exhaustive.
- The session took 12 minutes by the clock to the commit. That is far under the 25-minute estimate. It is reported
  as measured.
