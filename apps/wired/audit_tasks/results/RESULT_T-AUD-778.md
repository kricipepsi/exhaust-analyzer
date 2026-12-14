# Result

## Status
completed

## Summary
I did a full read of the 4 in-scope COMLab schema modules (`__init__.py`, `ingestion.py`, `response.py`,
`vocabulary.py`; 1479 lines) against CHARTER sections Data-flow map S7, Boundary invariants B4-B7 and Defect classes.
The area file `audit/logic_20261213/areas/T-AUD-778.md` rules both leads:

- L1 `REJECTED`. On the `diagnose()` path, composition coerces the C2..C9 counters to `int` and range-checks them.
  On a direct call, the schema takes a whole float and rejects a fractional one.
- L2 `REJECTED`. All 11 producer enums and the 6 response literals have the same members as their counterparts.

The file records 12 defects, each with a probe that reproduces it: 6 MEDIUM and 6 LOW.

- **MEDIUM, all reachable only by a direct schema call:**
  - D1-D3, a request sent with `vehicle_dna`:
    - D1: the request loses `fuel_delivery_type`.
    - D2: it keeps the displacement of a `confidence=NONE` decode.
    - D3: it ignores `emissions.downstream_trim_role`.
  - D4: a DTC with a trailing newline passes the `re.match` + `$` check.
  - D5: a `bool` is coerced into the C9 counters.
  - D6: `chemical_state` takes any free string, and the registry then silently drops an unknown label.
- **LOW:**
  - D7: a dead `freeze_frame_pids` mirror whose comments name consumers that do not read it.
  - D8-D12: docstrings or comments that contradict the code (enum counts, flag count, the raw-trim claim).

There is one out-of-scope lead, for T-AUD-775 (registry `schema_v2.py:127`).

## Files changed
All new and untracked. No commit was made; Cowork commits audit lanes, as it did for T-AUD-775 (`b67ff07a`).
- `repo/audit/logic_20261213/areas/T-AUD-778.md` (CREATE)
- `repo/audit/logic_20261213/probes/T-AUD-778/D1.py` .. `D12.py` (CREATE, 12 files)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-778.md` (CREATE)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-778.md` (CREATE, this file)

## Commands executed
- First action: `git status --porcelain` (empty), `git branch --show-current`, `git rev-parse --short HEAD`
  (`00648c3c` = BASE), `check_area.py T-AUD-778 --list | wc -l` (`4`); `wc -l` on the list (1479).
- Preconditions loop: `checked`, with no `MISSING` line.
- `grep -c '^[1-7]\. \*\*' audit/logic_20261213/CHARTER.md`: `7` (P2).
- Enum-set diff script (venv python) comparing COMLab against the `gaslab`, `obdlab`, `dtclab`, `vinlab` and
  `registry.schema_v2` enums, and the response literals against the vocabulary.
- Scratch validation runs on the `vehicle_dna` path, the DTC regex, the counter coercion and `chemical_state`.
- Each probe: `PYTHONDONTWRITEBYTECODE=1 $PY -X utf8 audit/logic_20261213/probes/T-AUD-778/D<n>.py`.
- Verification steps 1-3 (below), `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath ...`.

## Validation evidence
- Step 1: `OK area T-AUD-778: 4 modules read, 12 defects (12 reproduced, 0 unreproduced)`, `exit=0`. The earlier
  decisive failure, `ERROR no area file`, is gone.
- Step 2: `ERROR missing module labs/comlab/comlab/schemas/__init__.py`, `exit=1`.
- Step 3, `git status --porcelain`:
  ```
  ?? apps/wired/audit_tasks/progress_notes/T-AUD-778.md
  ?? apps/wired/audit_tasks/progress_notes/T-AUD-779.md
  ?? audit/logic_20261213/areas/T-AUD-778.md
  ?? audit/logic_20261213/areas/T-AUD-779.md
  ?? audit/logic_20261213/probes/T-AUD-778/
  ?? audit/logic_20261213/probes/T-AUD-779/
  ```
  The T-AUD-779 lines belong to a parallel row; I left them alone. This RESULT file adds one more line,
  `?? apps/wired/audit_tasks/results/RESULT_T-AUD-778.md`.
- ruff: `All checks passed!` (default and `--select S`). pyright: `0 errors, 0 warnings, 0 informations`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 prints `OK area T-AUD-778: 4 modules read, 12 defects (12 reproduced, 0 unreproduced)`, `exit=0`. |
| 2 | MET | Step 2 prints `ERROR missing module labs/comlab/comlab/schemas/__init__.py`, `exit=1`. |
| 3 | MET | `## Leads` rules L1 and L2, each `REJECTED` with its reason and `file:line` (for the reviewer to read). |
| 4 | MET | This row changed no tracked file; its files are untracked and all are in Files to touch. `git diff 00648c3c --stat` lists only other rows' paths, from parallel commits `b67ff07a`, `f361b40d` (T-AUD-775) and `26237102` (T-AUD-779) made during this run; `git diff --stat 00648c3c HEAD -- labs/comlab/comlab/schemas` is empty. |

## Decisions the task did not specify
- **Severity of the `vehicle_dna` defects.** D1-D3 are `MEDIUM`, not `HIGH`. `diagnose()` builds the request with
  `metadata` (`composition.py:241`), so the `vehicle_dna` path is reachable only by a direct call (R4 MEDIUM). D1
  could change a verdict on a direct call: a GDI-only rule is pruned on a non-MODERN era.
- **Class of a comment-only defect.** P2 has no class for comments. A comment that misstates a contract is
  class 5; the dead mirror field is class 4. Severity is LOW per R4.
- **L1 ruling.** I ruled L1 on the float path it names, as `REJECTED`. The adjacent `bool` coercion into the same
  counters is its own defect, D5, not a confirmation of L1.
- **Tip SHA.** The area file header records `f361b40d`, the HEAD at the finish. The read was done at BASE
  `00648c3c`; no in-scope file changed between the two.
- **No commit.** The task's Deliverables do not ask for one, and the last lane on this branch was committed by
  Cowork.

## Pre-existing changes preserved
- Parallel row T-AUD-779's untracked files: untouched.
- Commits `b67ff07a` and `f361b40d` (T-AUD-775) landed on the branch during the run: untouched.
- The ignored `labs/comlab/comlab/core/__pycache__/` was already there: untouched.

## Rollback
Delete the untracked files listed under Files changed. No tracked file changed and no commit was made.

## Remaining risks or uncertainties
- D1-D3 assume the `vehicle_dna` input should match the `metadata` path (`composition.py::_build_metadata`).
  The docstring at `ingestion.py:545-549` names only `symptom_dna` and `has_catalyst` as derived fields. If that list
  is meant to be complete, D1 and D3 become a documentation gap rather than a defect.
- D6 assumes `chemical_state` should be the enum, as its docstring says. Typing it `str` may be a deliberate
  tolerance; even so, the registry drops unknown labels without any signal.
- I did not test the probes in the green direction (that needs a fix, which R7 forbids). Each `NOREPRO` branch was
  checked by reading.

Branch and log:
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 00648c3c..HEAD
26237102 audit(T-AUD-779): lab contract modules logic area file, 7 defects with probes, note
f361b40d T-AUD-775: accept (ledger)
b67ff07a audit(T-AUD-775): COMLab schema and rule files C-L logic area file, 8 defects with probes, result (committed by Cowork)
```
None of these commits is this row's; this row made no commit. `26237102` (T-AUD-779) landed after the Validation
evidence above. It commits the T-AUD-779 files listed in step 3, so `git status --porcelain` now shows only this
row's four entries. It changes no in-scope file: `git diff --stat 00648c3c HEAD -- labs/comlab/comlab/schemas` is
still empty. Step 1, rerun at `26237102`, still prints
`OK area T-AUD-778: 4 modules read, 12 defects (12 reproduced, 0 unreproduced)`, `exit=0`.
