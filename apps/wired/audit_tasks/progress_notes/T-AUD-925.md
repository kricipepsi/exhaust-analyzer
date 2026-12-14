# T-AUD-925 progress note — rest-code register resync

## Baseline (First action, 2026-12-14T23:55:33Z)
- `git status --porcelain`: empty. Branch `audit-T-AUD-fixes-20261211`. `BASE=de5940ac`.
- A ledger commit `1e91840d ledger: T-AUD-919 accepted` landed on the branch (Cowork) between my First action and the
  next command; it touches no codeaudit file. `BASE` stays `de5940ac`.
- Preconditions: `checked`, no `MISSING`.
- Verification baseline: step 1 `2 failed, 12 passed, 35 deselected in 6.76s` (test_code_register_check[rest],
  test_code_register_coverage[rest]); step 2 `CLAIMS FAIL 95 error(s)`; step 3 empty.
- Dry run `resync_register.py --register rest-code --base 7dab60fa`: `moved 90 changed 4 gone 1 claims re-keyed 57
  crosscheck rows 4` (equals the task's Context). CHANGED K0426..K0429 (app.py 440/445/464/466), GONE K0430 (app.py:467).

## Readiness
(a) Starting state matches: clean tree, named branch, dry-run counts equal the Context line.
(b) Tests fail for the intended reason: rest code check says `apps/ui/app.py:712 no longer matches the candidates file`
    (lines moved by tonight's rows), coverage lists unregistered moved lines.
(c) Independent derivation: `git diff 7dab60fa -- apps/ui/app.py` shows T-AUD-828 removed `if dna_module:` (old 434)
    and dedented the block old 435-467 by 4 spaces. So each old line L in that block is now L-1:
    K0426 440->439, K0427 445->444, K0428 464->463, K0429 466->465, K0430 467->466. The resync's in-order pairing of the
    replace block gives L->L (off by one) and calls K0430 gone. Expected after-state: sweep `14 passed, 35 deselected`,
    checker `CLAIMS OK`.
(d) No contradiction blocks implementation.
(e) Teach-back: apply the resync for rest-code at base 7dab60fa and commit, then hand-correct the five mis-paired
    candidates (line, sha, text) and claim RK0302 to their dedented lines, with no code or doc edit. The decisive checks
    are the sweep's rest/dtclab/obdlab/wired/ui cases all passing and `check_code_claims.py --group rest` printing
    `CLAIMS OK`.

## Assumptions worked past
- K0430 is reported GONE but its line was not deleted (dedented to app.py:466). R1's "gone" rule covers a line a fix
  row deleted; this is R2's "rewritten line keeps its id": I move it to 466, I do not mark it removed.
- R2 "move cand_id/line": for a candidate row I also update `sha` and `text` to the new line, as resync_register.py does
  for a CHANGED line (the checker keys on line + sha).

## Work
1. `resync_register.py --register rest-code --base 7dab60fa --apply` -> `RESYNC rest-code base=7dab60fa moved 90
   changed 4 gone 1 claims re-keyed 57 crosscheck rows 4`; wrote candidates_rest.csv, claims_rest.csv,
   crosscheck_ui.csv. Commit `86d5a1aa`.
2. R2: K0426->439, K0427->444, K0428->463, K0429->465, K0430->466 (line, sha of the new line, stripped text), and
   RK0302 (cand K0427) line 445->444. Done with a csv-module script in `C:/4DApp/recheck/t925_fix.py` (outside the
   clone). Every corrected text equals the text the row held before the resync. No crosscheck row cites RK0302 or
   K0426-K0430 claims (`grep -n RK0302 crosscheck_*.csv`: no hit). Commit `ede613c1`.
3. R2 new lines: none needed. `test_code_register_coverage[rest]` passes, so no unregistered candidate line is left.

## VERIFICATION GATE
- Step 1: `14 passed, 35 deselected in 4.59s` (base `2 failed, 12 passed, 35 deselected`). The previous failure,
  `apps/ui/app.py:712 no longer matches the candidates file`, is gone.
- Step 2: `CLAIMS OK group=rest candidates 422 covered claims 466` (base `CLAIMS FAIL 95 error(s)`).
- Step 3: no line for this row's files after its commits. The remaining lines belong to parallel rows:
  T-AUD-924 (candidates_comlab.csv, claims_comlab.csv, crosscheck_comlab.csv, progress_notes/T-AUD-924.md) and
  T-AUD-926 (labaudit/comlab_wiki_candidates.csv, labaudit/comlab_wiki_claims.csv, progress_notes/T-AUD-926.md).
  None was touched.
- Criterion 2: `git diff --stat 86d5a1aa~1 86d5a1aa` and `git diff --stat ede613c1~1 ede613c1` list only
  codeaudit/candidates_rest.csv, claims_rest.csv, crosscheck_ui.csv.

## CODE REVIEW
- No code, wiki or doc text changed (R3); only rest register CSVs.
- No id renumbered, no row deleted; no register re-extracted.
- CSV writes use the csv module with `lineterminator="\n"`, as resync_register.py does. The R2 diff has 6 lines only.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + baseline + R1 + R2 + verification | 2026-12-14T23:55:33Z | 2026-12-14T23:57:19Z | 1.8 | ABSENT |
