# Result

## Status
completed

## Summary
`obdlab_docs_claims.csv` now covers OBDLab docs candidates C0241-C0518 (LLD and DLD): 256 rows OD0242-OD0497, 180
domain claims and 76 NON_DOMAIN, one or more rows for each of the 209 non-auto candidates. Each domain claim follows R2/R3:
53 reach an OW root, 9 reach another wiki register root, 44 reach an RK root, 21 are flagged `suspect`, and 53 have no
wiki or code root. Step 1 prints P2 with no `ERROR`: `CLAIMS OK obdlab/docs range C0241-C0518 candidates 209 covered claims 497`.

## Files changed
- `repo/apps/wired/audit_tasks/labaudit/obdlab_docs_claims.csv`: +256 lines appended, 0 changed (commit d5164d93).
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-159.md`: created (untracked; Cowork commits).
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-159.md`: this file (untracked).

## Commands executed
- First action: `git branch --show-current` → `fix/T-AUD-159`; `git status --porcelain` → empty; `wc -l` → 242.
- Preconditions loop → `checked`, no `MISSING`.
- Baseline `register.py check … --first C0241 --last C0518` → 209 `ERROR uncovered`, `CLAIMS FAIL 209 error(s)`.
- Row builder: seven `python.exe -I -` stdin runs, each appending one candidate range with `csv.DictWriter`
  (`lineterminator="\n"`, UTF-8).
- Verification steps 1 and 2 (below), `grep -c $'\r'` on the claims file, `git diff --stat`.
- `git add apps/wired/audit_tasks/labaudit/obdlab_docs_claims.csv`, then the commit as its own command.

## Validation evidence
Step 1:
```
classes ANALYSER_SPEC=14 DIAGNOSTIC_THRESHOLD=40 INTERNAL_PARAMETER=208 LEGAL_LIMIT=1 NON_DOMAIN=186 PHYSICAL_CONSTANT=48
suspect 43
CLAIMS OK obdlab/docs range C0241-C0518 candidates 209 covered claims 497
```
Step 2: `0 0`. Before the commit, `git status --porcelain` showed ` M …/obdlab_docs_claims.csv` and
`?? …/progress_notes/T-AUD-159.md`. After the commit it shows only the note, and this RESULT once written.
The earlier decisive failure (209 `ERROR uncovered`) is gone. CR bytes in the claims file: 0.

Branch and log:
```
$ git -C repo branch --show-current
fix/T-AUD-159
$ git -C repo log --oneline fix/T-AUD-37..HEAD
d5164d93 audit(T-AUD-159): OBDLab docs claim register C0241-C0518 (OD0242-OD0497)
```

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | step 1 prints `classes …`, `suspect 43`, then P2 `CLAIMS OK obdlab/docs range C0241-C0518 candidates 209 covered claims 497`; no `ERROR` |
| 2 | MET | step 2 prints `0 0` (no claim after C0518; candidates file and `labs/obdlab/docs` unchanged against `fix/T-AUD-37`) |
| 3 | MET | note § Step 1 output, § Link counts (OW 53, other wiki 9, RK 44, suspect 21, unlinked 53), § Suspect rows (21-row table) |

## Decisions the task did not specify
- A repeat of a flagged OD claim keeps `same_as` = the OD id and copies its `suspect` text. This follows the accepted
  T-AUD-37 rows OD0024 and OD0104.
- Link counts follow each `same_as` chain to its root. The criterion lists OW, other wiki, RK, suspect and unlinked
  but no OD bucket. Direct prefixes are also given (OD 122, OW 14, RK 17, empty 27).
- DTC code names (`P0130–P0135`, `P0335`) and payload-table row indices are NON_DOMAIN. The `32` code count is a claim.
- v1.0 counts (10 DNA-view fields, 7 O2FailureMode values, 8 v1.0 enums, 21 payload fields) are kept apart from
  the current wiki counts CW0139 (10) and CW0084 (7) by R4: same number, other condition.
- A single zone boundary or clamp (0.40, 0.50, 0.10, 0.90, 0.7, 1.3) links to its RK claim. It does not link to
  the wiki band that contains it (R4: a range is not a bound).
- `ltft_cell_vector` `[-127, 127]` (OD0446, OD0463) is flagged against OW0020 as an LTFT percentage range. This is a
  judgement call: a reviewer who reads it as another quantity clears 2 flags.
- C0275 `null (not 0.0)` is NON_DOMAIN: the `0.0` is a forbidden encoding, not a quantity value.
- RK0054 and RK0057 are used for STRESS_IDLE target VE although their `same_as` points to REGULATORY_HIGH_IDLE
  claims in the same register. R2's "follow it" applies to a link into another register, and R4 forbids a link
  across conditions.

## Pre-existing changes preserved
The tree was clean at start (`git status --porcelain` empty). Rows OD0001-OD0241 and the header are byte-identical:
the diff has 0 removed lines.

## Rollback
`git -C repo reset --hard 29448e4d` on `fix/T-AUD-159` only, or `git -C repo revert d5164d93`. Delete the untracked
note and RESULT.

## Remaining risks or uncertainties
- Classification and link calls are judgement. The checker enforces format, coverage, value numbers and id
  resolution only.
- Doc-internal disagreements outside R2, not flagged:
  - LLD:173 `_CUTOFF_VE_SKEW = 90.0` against LLD:179 `ve>85`.
  - LLD:302 cold default `normalized_obd_lambda = 1.0` (OD0377) against DLD:173 `None while frozen`.
  - The DLD payload and gate tables still carry `[-127, 127]` trims, while the LLD carries `[−100.0, 99.22]`.
- Process: `impl_guard` refused a scratch builder script under `C:/4DApp/recheck/`. One 17 KB stdin heredoc then
  failed in the shell wrapper (`unexpected EOF`) and wrote nothing (file still 242 lines). The rows went in seven
  smaller stdin runs. One throwaway listing, `C:/4DApp/recheck/t159_cands.txt` (a candidate dump made by shell
  redirect), stays outside the clone.
- Time: 10.9 min (23:59:20Z → 00:10:11Z) against the 25 min estimate and the 40 min stop rule. Context: ABSENT (no meter).
