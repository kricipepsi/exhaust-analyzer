# T-AUD-749 progress note — COMLab uncited literals, slice B (F-D1-18)

## Baseline (First action, 2026-12-14T00:22:10Z)

- `git status --porcelain`: empty. Branch `audit-T-AUD-fixes-20261211`. `BASE` = `ef616265`.
- Preconditions: `checked`, no `MISSING` line.
- Verification step 1 on base:
  `rest by file: {'labs/comlab/comlab/core/fault_atlas_router.py': 1, 'labs/comlab/comlab/schemas/ingestion.py': 41, 'labs/comlab/comlab/schemas/response.py': 1}`
- Verification step 2 on base: `comment-check-done` only.
- Per-line population (D1 script `uncited_literals.tsv`, run into `C:/4DApp/recheck/`): ingestion.py 151-253 = 25
  literals (T-AUD-710, out of scope); ingestion.py 342-408 = 16 literals on 9 lines (342, 350, 353, 356, 359, 368,
  382, 398, 408); response.py:127 = 1; fault_atlas_router.py:42 = 1. In scope: 18 literals.

## Readiness challenge

(a) Starting state matches: clean tree, branch and BASE as stated; the probe reports the three COMLab files. The
    count differs (16 in 342-408, not 18): soft finding 2.
(b) The probe fails for the intended reason: the 18 in-scope literals are listed in `uncited_literals` (no `wiki`
    on the line, above it or below it).
(c) Independent expected value: after the edits the ingestion.py key falls from 41 to 25 (the 25 T-AUD-710 literals
    on lines 151-253), and the response.py and fault_atlas_router.py keys disappear. A full "no labs/comlab key" is not
    reachable in this row (soft finding 1).
(d) No hard contradiction. Three soft findings, recorded in `T-AUD-749.blocker.json` with the chosen interpretation.
(e) Teach-back: I add `# wiki: <File>.md §N` comments to the 9 ingestion.py lines, response.py:127 and
    fault_atlas_router.py:42, each naming a COMLab wiki section that states the value, and add a §7 design-parameter
    table to 02_lab_input_contract.md for the values no section states. The decisive check is the F-D1-18 probe (no
    in-scope line left) plus the comment-only diff check that prints only `comment-check-done`.

## Citation map (value -> section)

| line | values | section | why |
|---|---|---|---|
| ingestion.py:342 | −200, 198.44 | 02 §2 | §2 row `total_trim_correction_delta` −200…+198.4 |
| ingestion.py:350/353/356/359 | −100, 99.22 | 02 §2 | §2 states the SAE J1979 per-trim-PID top +99.2 % ("each trim PID") and names shrtft1+longft1 |
| ingestion.py:368 | 0.7, 1.3 | 02 §2 | §2 row `normalized_obd_lambda` 0.7–1.3 |
| ingestion.py:382 | −100, 100 | 02 §7 (new) | no section states it |
| ingestion.py:398 | 18 | 02 §7 (new) | §2a rail bands state no 18 V bound |
| ingestion.py:408 | 100 | 02 §7 (new) | no section states it |
| response.py:127 | 100 | 02 §7 (new) | 07 Stage D names the field but states no bound |
| fault_atlas_router.py:42 | 1e-9 | 09 §CONCEPT_ABSTAIN | 09 line 76 states `_MARGIN_EPSILON` 1e-9 (soft finding 3) |

## Assumptions worked past

1. Step 1's "no `labs/comlab/` key" read as "no in-scope line left": the 25 literals on ingestion.py 151-253 belong to
   T-AUD-710 (pending, out of scope here).
2. The goal's count "18" for 342-408 is the tree's 16; the row's total is 18, not 20.
3. `_MARGIN_EPSILON` is cited to `09_calibration_confidence.md §CONCEPT_ABSTAIN`, which states it, and not to a new
   design row: R2 applies only when no section states the value. The anchor is the non-numeric form the two
   neighbouring constants already use.
4. The new section is numbered `## 7.` so the D1 grammar (`HEAD_RE`, numeric heading) resolves `§7`.

## Parallel-row interleave (facts, not touched)

- T-AUD-714 and T-AUD-759 committed on the same branch while this row ran: `4ecc8c68`, `158a2548`, `93cafcee`,
  `2aa77272`, and later `73d1ab24`. My commit 1 is `b820b11b` (parent `2aa77272`). For a short time another session
  amended it into `3ec8bbde` (it folded in `RESULT_T-AUD-759.md`). That session then undid the amend (reflog
  `b820b11b HEAD@{2}: T-AUD-759: undo mistaken amend of T-AUD-749 commit`). Commit 1 now holds only this row's 4
  files. The effective BASE of this row is `2aa77272`. Commit 2 is `b256faf9`. `73d1ab24` (T-AUD-759) lies between
  them, so `HEAD~2` in step 2 resolves to `b820b11b`, not to the base.

## VERIFICATION GATE

| step | command | result |
|---|---|---|
| 1 | `F-D1-18.py \| grep 'rest by file'` | `rest by file: {'labs/comlab/comlab/schemas/ingestion.py': 25}` (base: fault_atlas_router 1, ingestion 41, response 1). The 25 are lines 151-253 (T-AUD-710). response.py and fault_atlas_router.py keys gone. |
| 2 | comment-only check, `git diff 2aa77272 -U0 -- '*.py'` (the real base) and as written (`HEAD~2` = `b820b11b`) | only `comment-check-done` in both runs |
| 3 | `pytest -p no:cacheprovider -q registry tests` in labs/comlab | `1100 passed, 5 skipped in 9.45s`, no failed/error (base in spec 1093: the +7 come from parallel rows; this row adds no test); case_library.html restored |
| 4 | `git status --porcelain` | after commit 2: empty for this row's files |
| gate | `py_compile`, `ruff check`, `ruff check --select S`, pyright on the 3 .py files | compiled; `All checks passed!` ×2; `0 errors, 0 warnings, 0 informations` |

## CODE REVIEW

- Every changed .py line differs only after its `#` (step 2). No value, no statement changed (R3).
- Each citation names a file under `labs/comlab/wiki/` with a `§` anchor (R1): `02_lab_input_contract.md §2` (states
  −200…+198.4, the per-trim-PID +99.2 % and `normalized_obd_lambda` 0.7–1.3), `02_lab_input_contract.md §7` (new
  design rows), `09_calibration_confidence.md §CONCEPT_ABSTAIN` (states `_MARGIN_EPSILON` 1e-9).
- §7 is numbered so the D1 `HEAD_RE` resolves it; its rows use the R2 columns and source text verbatim.
- No test added (R4). Out-of-scope lines 151-253 untouched.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + implementation + verification | 2026-12-14T00:22:10Z | 2026-12-14T00:26:47Z | 4.6 (computed) | ABSENT |
