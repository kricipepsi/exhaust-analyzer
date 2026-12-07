# Result

## Status
completed

## Summary
I ruled the 186 RULE rows `CK1107`–`CK1330` of `apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` against the wiki registers (CW, W, TW/OW and the others) and `C:/4DApp/external_research/wiki_claims_closing.csv`. Only `wiki_claim`, `wiki_value`, `verdict` and `note` changed, and the sheet was written with Python `csv`. Verdicts: `CODE_ONLY` 130, `MATCH` 27, `MISMATCH` 29, `INTERNAL` 0 (total 186). The full table, the precedents followed and the judgement calls are in `progress_notes/T-AUD-51.md`.

## Files changed
- `repo/apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv`: 186 rows changed in 4 fields (186 insertions, 186 deletions).
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-51.md`: created.
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-51.md`: created (this file).

## Commands executed
- First action: `git branch --show-current` → `fix/T-AUD-51`; `git status --porcelain` → empty; slice count → `186`.
- Preconditions loop → `checked`, no `MISSING`.
- Baseline step 1 → `373`, `0`.
- P3/P5 recount: a Python `Counter` over the slice gave classes 107/63/11/5 and notes 178/6/2, which match the task.
- Register searches: a read-only Python grep (`C:/4DApp/recheck/aud51/s.py`) over the 7 registers plus the closing file, by quantity, condition and value. The patterns are in each CODE_ONLY note. A second pass looked up how the accepted slices ruled the same quantity.
- Rulings: four `C:/4DApp/.venv/Scripts/python.exe -I -` stdin runs (16, 62, 68 and 40 rows). Each one read the sheet and asserted a byte-identical `csv` round-trip. It asserted that each target row is a slice RULE row and that each cited `wiki_claim` is a root claim. It filled `wiki_value` (the closing value for `FIX_` claims) and wrote the sheet with `\n` line ends. The last run asserted that no slice RULE row is left.
- Verification steps 1 and 2, verbatim.
- Field compare against `git show 124d5a0:…/crosscheck_comlab.csv`.

## Validation evidence
```
# step 1
187
0
# step 2
0
186
CK1107
CK1330
```
- Expected: step 1 prints P4 = 187, then 0. Step 2 prints 0, P2 = 186, `CK1107`, `CK1330`. All lines match.
- Previous decisive failure absent: the baseline printed 373 RULE errors. Now 187 remain, all outside the slice (rows after `CK1330`). No other `ERROR` line.
- Field compare: `other fields changed: []`, `{'CODE_ONLY': 130, 'MATCH': 27, 'MISMATCH': 29} 186`. The sheet has 0 `\r` bytes.

## Criteria
| # | Verdict | Evidence |
|---|---|---|
| 1 | MET | Step 1 prints `187` then `0`. |
| 2 | MET | Step 2 prints `0`, `186`, `CK1107`, `CK1330`. |
| 3 | MET | `progress_notes/T-AUD-51.md` § Rulings has a 186-row table (claim, code value, wiki claim, wiki value, verdict) and the verdict counts. |

## Decisions the task did not specify
- `### Context ###` lists six files (160 rows). The slice also has `misfire.json` 13, `exhaust_leak.json` 8 and `rich_mixture.json` 5 RULE rows. I ruled all 186, because R1 and P2 define the slice by claim range.
- CK1112 / CK1114 (ERR-CF-009): CATALYST_OVERWHELMED mapping taken from the already-ruled CK1113 (→ W0446). HC → MISMATCH W0445. Lambda → CODE_ONLY: no CATALYST_OVERWHELMED lambda claim exists, and W0112 is the working-cat breakthrough window.
- CK1117/CK1123: healthy post-cat O2 0.6-0.7 V → MISMATCH OW0230 0.4–0.6 V.
- CK1119: W0192 (CO post-cat ceiling < 0.3) chosen over W0185 (normal range).
- CK1126/CK1127: CW0089 (ERR-EF-001 saturated > ±25 %), the CW register first per R2. W0347 (FIX_SOURCED ±35 %) was not used.
- CK1132: closed-loop entry ECT 70 °C → MATCH root CW0184 (70 °C). CW0185 lists 75 °C for closed-loop diagnostics; the wiki states both.
- CK1135: charging 13.5-14.5 V → MISMATCH CW0096 ~13.5–14.7 V.
- CK1143 (ECU rich bias) → MISMATCH W0411 RICH_MIXTURE. CK1215 → MISMATCH W0466 TIMING_RETARDED. CK1220 → MISMATCH W0421 IGNITION_MISFIRE. CK1298 → MISMATCH W0412 LEAN_MIXTURE (gas state as CK0939). These apply the R3 fault-name rule.
- CK1165: cross-counts ≥ 8 / 10 s → MATCH OW0145 (healthy floor, stress idle).
- CK1254: W0600 > 500 used (as CK0491/CK0500). CW0255 (> 800, itself flagged suspect) is cited in the note.
- CK1255: CODE_ONLY. The suspect's W0652 (CO ≈ 0) is the POA turbo-seal sub-mode, so this follows CK0502 and CK0950.
- CK1307: ambient-air CO2 < 1 % → MISMATCH W0215 ≈ 0.04 %. The ceiling contains the wiki value, but R3 gives a MATCH only on the value or an end of it.
- Rulings were applied in four stdin batches. `impl_guard` refused a helper script file outside `### Files to touch ###`, and a single large heredoc failed in bash before Python ran.

## Pre-existing changes preserved
The tree was clean at the start (`git status --porcelain` empty). No other file in the clone was touched.

## Rollback
To undo, run `git revert 789c1df` on `fix/T-AUD-51` (plus the RESULT commit), or `git restore --source dba27f9 -- apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv`.

## Remaining risks or uncertainties
- The judgement calls above are the rows most likely to be re-ruled. Each row's `note` names the wiki claim and the condition used.
- CK1307 (MISMATCH) and CK1122 (MISMATCH vs TW0347 ≥ 20, where CK1076 ≥ 20 is a MATCH) apply the strict R3 end-or-element test. A reviewer may treat a compatible ceiling or floor differently.
- In five CODE_ONLY notes (CK1137, CK1176–CK1178, CK1181), the shell collapsed `\\.` to `\.` in the grep pattern text. They read `12\.4` and `10\.5`, which are the regexes run.
- Outside the clone, Bash wrote a throwaway read-only search helper `C:/4DApp/recheck/aud51/s.py` (the contract's place for throwaway files). It is not a task deliverable.

## Branch and log
```
$ git -C C:/4DApp/repo branch --show-current
fix/T-AUD-51
$ git -C C:/4DApp/repo log --oneline 124d5a0..HEAD
789c1df docs(T-AUD-51): rule COMLab code-wiki slice 6 (CK1107-CK1330, 186 rows)
dba27f9 T-AUD-51: author slice 6 of 7 (186 RULE rows)
```
(Captured before this RESULT was committed. One more commit, `docs(T-AUD-51): RESULT`, follows on the same branch; it also carries the note's `## Time` section. `dba27f9` is Cowork's authoring commit.)
