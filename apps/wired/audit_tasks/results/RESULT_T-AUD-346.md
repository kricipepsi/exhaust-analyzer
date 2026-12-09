# Result

## Status
completed

## Summary
CF-002 hc in `labs/comlab/registry/rules/catalyst_failure.json` changes from `lt 50.0` to `le 35.0` ppm (S023 healthy
warm-idle HC 0-35 ppm; = wiki W0402; CK0352). The NEW `test_t_aud_346_fix_values` pins the value. On the base it fails
with `assert [('lt', 50.0)] == [('le', 35.0)]`; after the edit it passes. The comlab register is re-keyed (K2541
CHANGED, no GONE line), CK0352 is CONFIRMED, and facts are rebuilt (F0134 PARTLY -> CONFIRMED).

Branch: `audit-T-AUD-346` (`git -C repo branch --show-current`).
`git -C repo log --oneline cb265a30..HEAD`:
```
<docs commit: progress note and RESULT>
84809b22 audit(T-AUD-346): re-key comlab register for CF-002 hc <= 35.0; rule CK0352 CONFIRMED; rebuild facts
a9e914e3 fix(T-AUD-346): CF-002 hc <= 35.0 ppm (S023 healthy warm-idle 0-35, = W0402), with NEW test_t_aud_346_fix_values
```
(The final log, with the docs commit sha, is printed in the chat at the finish line.)

## Files changed
- `labs/comlab/registry/rules/catalyst_failure.json`: CF-002 hc operator `lt` -> `le`, value `50.0` -> `35.0` (2 lines).
- `labs/comlab/registry/tests/test_catalyst_failure_rules.py`: NEW `test_t_aud_346_fix_values` (+12 lines).
- `apps/wired/audit_tasks/codeaudit/candidates_comlab.csv`: K2541 hash and text (by `resync_register.py`).
- `apps/wired/audit_tasks/codeaudit/claims_comlab.csv`: CK0352 value `< 50.0` -> `≤ 35.0`.
- `apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv`: CK0352 code_value `≤ 35.0`; note appended
  `T-AUD-346: now <= 35.0 (S023 healthy warm-idle HC 0-35 ppm; = wiki W0402).`
- `labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv`: CK0352 `CONFIRMED`, fix_value and dispute empty, row `T-AUD-346`,
  note `Stale verdict: it attacked < 50.0; the code now holds <= 35.0 (S023 healthy warm-idle HC 0-35 ppm; = wiki W0402).`
- `labs/gaslab/audit_tasks/wikiaudit/FACTS.csv`: F0134 status PARTLY -> CONFIRMED (by `facts.py build`).
- `apps/wired/audit_tasks/progress_notes/T-AUD-346.md`, this RESULT (created).
- Not changed: `retired.csv`, `FACT_MEMBERS.csv` (nothing retired; membership the same).

## Commands executed
First action and Preconditions as written; Verification steps 1, 2, 5, 6 and the v7 run on the base
(`BASE_RUN: 20261210_002819`); the NEW test with `-k t_aud_346` on the base; the R1 edit through `json`; Verification
steps 1-4; `resync_register.py --register comlab-code --base cb265a30` (dry run, then `--apply --drop-gone`); the `csv`
edits; `facts/facts.py build`; the full Verification block 1-7; `apps/ui` pytest; `py_compile`, `ruff check`,
`ruff check --select S`, `pyright` on the test file.

## Validation evidence
| step | base | after |
|---|---|---|
| 1 comlab `registry tests` | `992 passed, 5 skipped` | `993 passed, 5 skipped` (no `failed`) |
| 2 apps/wired | `200 passed` | `200 passed` (no `failed`) |
| 3 fault_family / fault_code / state / confidence / perception_gap / demotion_note_contains | 96 / 175 / 8 / 132 / 75 / 5 | 96 / 175 / 8 / 132 / 75 / 5 |
| 4 moved cases | — | `EXT-213 catalyst_failure -> catalyst_failure FAIL -> FAIL`; `compared 314` |
| 5 claims | 4 x `CLAIMS OK` | 4 x `CLAIMS OK` (comlab 754/808, gaslab 188/191, rest 406/447, vinlab 122/122) |
| 6 facts | CONFIRMED 110, CONTRADICTED 2, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 275 | CONFIRMED 111, CONTRADICTED 2, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 274 |
| 7 `git status --porcelain` | empty | empty after the docs commit |
| apps/ui (report-only) | 138 passed (task baseline) | `138 passed` |

EXT-213 (synthetic): only `verdict.differential_siblings` changes. CF-002 drops from 0.9 to 0.851 because its hc row
no longer fires; the outcome (FAIL) and fault_family (catalyst_failure) do not change. This is an honest delta; no
case or rule was refitted.

Previous decisive failure absent: the NEW test failed on the base (`assert [('lt', 50.0)] == [('le', 35.0)]`) and
passes now.

Changed facts counts: CONFIRMED +1 (110 -> 111), PARTLY -1 (275 -> 274); F0134.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | NEW test red on base (failing line above), green after; step 1 `993 passed, 5 skipped`, step 2 `200 passed`, no `failed` |
| 2 | MET | `git diff cb265a30 -- labs/comlab/registry/rules/catalyst_failure.json`: only CF-002 hc operator and value |
| 3 | MET | Step 4 case EXT-213 and the per-dimension counts before and after are in the table above |
| 4 | MET | Step 5: four `CLAIMS OK`; step 6: `OK facts`; CK0352 updated per R6 |
| 5 | MET | Step 7 empty after the docs commit; all three commits on `audit-T-AUD-346` |

## Decisions the task did not specify
- R3: no description edit. CF-002's description does not state `< 50` ppm HC.
- Register value form: `≤ 35.0` in the claims and crosscheck value columns (the form these files use for `le`, as
  `≤ -15.0` for CK0283); ASCII `<=` in the notes, as T-AUD-345 and T-AUD-339 wrote them.
- The crosscheck `verdict` column stays `MISMATCH`. R6 names only the code value and the note.
- Line endings: each CSV keeps its working-tree ending (claims LF as left by the resync tool, crosscheck and RULINGS
  CRLF). The index is LF for all three (`eol=lf`), so the committed blobs do not depend on this choice.
- The progress note and this RESULT are committed as a third `docs(T-AUD-346)` commit (the T-AUD-345 pattern), so
  that step 7 prints nothing.

## Pre-existing changes preserved
None: the tree was clean at the First action. `case_library.html` is restored after every comlab run.

## Rollback
`git -C repo reset --hard cb265a30` on `audit-T-AUD-346` only, or `git revert` the three commits.

## Remaining risks or uncertainties
- F0134 now reads CONFIRMED, but it also holds CK0524 (`labs/comlab/registry/rules/misfire.json:228`, MF-004 hc
  `< 50.0`), which still holds the old edge. misfire.json is outside this row; its own phase 7 row must re-check F0134.
- The context percentage is `ABSENT` (no meter in this session).
