# Result

## Status
completed

## Summary
Line 111 of `labs/comlab/wiki/02_lab_input_contract.md` now holds the R1 trim-band text (STFT ±0–5, LTFT ±0–8,
±8–10 compensating, ±10 problem onset, >±25). The comlab wiki register was re-keyed (one CHANGED line, no GONE),
CW0086-CW0088 and the eight CW0086 crosscheck rows were set per R3, and the facts were rebuilt. No facts status
count changed.

## Files changed
- `labs/comlab/wiki/02_lab_input_contract.md`: line 111 (commit `269e13b9`).
- `apps/wired/audit_tasks/labaudit/comlab_wiki_candidates.csv`: C0154 hash and text (resync `--apply`).
- `apps/wired/audit_tasks/labaudit/comlab_wiki_claims.csv`: CW0086, CW0087, CW0088.
- `apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv`: CK0268, CK0270, CK0321-CK0326 (`wiki_value`, `note`).
- `labs/gaslab/audit_tasks/wikiaudit/FACTS.csv`, `FACT_MEMBERS.csv`: rebuilt, byte-identical to BASE (no git change).
- `apps/wired/audit_tasks/progress_notes/T-AUD-363.md`, this RESULT (commit 3).

## Commands executed
- First action and Preconditions (as written in the task).
- `resync_register.py --register comlab-wiki --base 4f6803dc` (dry run), then the same with `--apply`.
- A Python `csv.DictReader`/`DictWriter(lineterminator='\n')` script for R3.
- `facts/facts.py build`, then Verification steps 1-4.

## Validation evidence
- Dry run: `CHANGED C0154 wiki/02_lab_input_contract.md:111->111 ...`; `RESYNC comlab-wiki base=4f6803dc moved 0 changed 1 gone 0 claims re-keyed 4 (dry run)`.
- Step 1: `±0–5 % STFT and ±0–8 % LTFT within authority (S037 OEM healthy STFT −5 to +5 %; S030 good LTFT 5–8 %); ±8–10 % compensating; from ±10 % a single trim is a problem (S030), the edge the rules use; >±25 %`
- Step 2: `CLAIMS OK group=comlab candidates 753 covered claims 807`, `CLAIMS OK group=gaslab candidates 188 covered claims 191`, `CLAIMS OK group=rest candidates 406 covered claims 447`, `CLAIMS OK group=vinlab candidates 122 covered claims 122`. These are the same as the baseline.
- Step 3: `OK facts: 2087 facts, 3803 claims; domain code claims 924 each in one fact; status CONFIRMED 120, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 266`. This is the same as the baseline.
- Step 4: empty after commit 3 (see Criteria 4).
- Previous decisive failure absent: step 1 no longer prints P0.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 prints the R1 line exactly |
| 2 | MET | `git diff 4f6803dc -- labs/comlab/wiki` has one `-` and one `+` line (line 111) |
| 3 | MET | four `CLAIMS OK`; `OK facts`. Changed facts counts: none. CONFIRMED 120, DESIGN_PARAMETER 508, OPEN 1193 and PARTLY 266 are unchanged from the baseline, and FACTS.csv and FACT_MEMBERS.csv have no git diff |
| 4 | MET | `git status --porcelain` empty after commit 3 on `audit-T-AUD-363` |

## Decisions the task did not specify
- For the R1 edit I used a byte-level replacement of the old line and asserted that it was unique. This keeps the LF
  ending and leaves every other byte the same.
- The CSVs are written with `lineterminator='\n'`, because all three files were LF on the base (`file`).

## Pre-existing changes preserved
None existed (the baseline `git status --porcelain` was empty).

## Rollback
Run `git revert` on the three `audit-T-AUD-363` commits, or drop the branch. `main` was not touched.

## Remaining risks or uncertainties
- The `## Time` clock readings show about 1.4 min of wall-clock from First action to the finish line (from `date -u`).

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-363
$ git -C repo log --oneline 4f6803dc..HEAD
b8d87a61 audit(T-AUD-363): re-key comlab wiki register; CW0086-CW0088 and CW0086 crosscheck rows match the new trim bands
269e13b9 docs(T-AUD-363): comlab wiki trim bands match S030/S037 and the ±10 % rule edge
```
Commit 3 (the note and this RESULT) is on top of these. A file cannot hold its own commit's sha.
