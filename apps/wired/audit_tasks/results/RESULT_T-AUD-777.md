# Result

## Status
completed

## Summary
Logic audit of the COMLab registry tools (`labs/comlab/registry/tools/`, 3 files, 1371 lines at the tip). The area
file `audit/logic_20261213/areas/T-AUD-777.md` records a full read of all 3 modules. It confirms lead L1 and lists 8
defects, each reproduced by a probe under `audit/logic_20261213/probes/T-AUD-777/`:
- D1 and D2 (class 5, MEDIUM). Both tools split the corpus `dtcs` cell on `,` only, but the corpus separates codes
  with `|` (4 rows) or `; ` (1 row). The tracked `corpus_meta.json` already holds `["P0171|P0300"]`.
- D3 (class 3, MEDIUM). A blank family skips the petrol-v1 scope check and is kept as a "core diagnostic case".
- D4 (class 3, MEDIUM). The NEW- placeholder rows have blank measurements but expect `named_fault` at 0.65-0.90.
- D5 (class 4, LOW). The `relabel` disposition has no producer.
- D6 (class 4, LOW). The build inputs are not in the repo, so `main()` cannot re-run.
- D7 (class 4, LOW). `meta_family_counts` is computed and never read.
- D8 (class 4, MEDIUM). The emitted search script calls JavaScript `.strip()`, which does not exist, so the search box
  never filters.

Out-of-scope lead: `case_011` has a blank family in `corpus_curated.csv:209` (T-AUD-672).

## Files changed
- `repo/audit/logic_20261213/areas/T-AUD-777.md` (new)
- `repo/audit/logic_20261213/probes/T-AUD-777/D1.py` … `D8.py` (new, 8 files)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-777.md` (new)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-777.md` (new, this file)

## Commands executed
- First action: `git status --porcelain` (empty), `git branch --show-current` (`audit-T-AUD-fixes-20261211`),
  `git rev-parse --short HEAD` (`0c8c6092` = BASE), `check_area.py T-AUD-777 --list | wc -l` (`3`).
- Preconditions loop: `checked`, no `MISSING`.
- `wc -l labs/comlab/registry/tools/*.py` (4 + 548 + 819 = 1371), and
  `git log --oneline b2f3636c..HEAD -- labs/comlab/registry/tools/` (`39eeb9b0` T-AUD-735).
- Venv Python one-liners on `corpus_curated.csv` and `corpus_meta.json` (header, family counts, `dtcs` formats,
  value ranges).
- Each probe `D1..D8.py` run alone, then Verification steps 1-3.
- `py -m ruff check`, `py -m ruff check --select S`, and `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`
  on the probes.

## Validation evidence
```
# 1.
OK area T-AUD-777: 3 modules read, 8 defects (8 reproduced, 0 unreproduced)
exit=0
# 2.
ERROR missing module labs/comlab/registry/tools/__init__.py
exit=1
# 3. (final run, after T-AUD-776 committed its files)
?? apps/wired/audit_tasks/progress_notes/T-AUD-777.md
?? audit/logic_20261213/areas/T-AUD-777.md
?? audit/logic_20261213/probes/T-AUD-777/
```
Expected success seen: the OK line with `3 modules read` and exit 0. The previous decisive failure is absent: before
this work there was no area file, so the checker could only print `ERROR no area file`. ruff: All checks passed (both
runs). pyright: 0 errors, 0 warnings, 0 informations.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 printed `OK area T-AUD-777: 3 modules read, 8 defects (8 reproduced, 0 unreproduced)`, `exit=0` (rerun at HEAD `2949e5ef`, same output). |
| 2 | MET | Step 2 printed `ERROR missing module labs/comlab/registry/tools/__init__.py`, `exit=1`. |
| 3 | MET (reviewer to confirm by reading) | `## Leads` rules L1 `CONFIRMED (D1, D2, D3, D4)`, with class 2 examined and rejected. |
| 4 | MET | `git diff 0c8c6092 --stat` is empty (no tracked file changed). `git status --porcelain` lists only the 3 T-AUD-777 paths of `### Files to touch ###`, plus this RESULT (created after that run). |

## Decisions the task did not specify
- No commit. The header allows a local commit, but Deliverables do not ask for one. The branch is a shared audit
  branch, not `fix/T-AUD-777`, and step 3 says "nothing after the lane commit". So I left the files untracked for
  Cowork's lane commit.
- The tip SHA in the area file is BASE `0c8c6092`. T-AUD-776 then committed `52d0cb93` and `2949e5ef` on the same
  branch during my session. `git diff --stat 0c8c6092 HEAD -- labs/comlab/registry/tools/ <corpus files> check_area.py`
  is empty, so the audit holds at `2949e5ef` too.
- Pin drift: P1 says 1370 lines, and the tip has 1371 (T-AUD-735 added `output_path` to `render_case_library.main`).
  This is SOFT, so I wrote no blocker JSON. It is recorded in the area header and the note.
- Consumer contract for L1: `load_corpus.py` does not read `corpus_curated.csv`, so the tracked
  `corpus_curated.csv` and `corpus_meta.json` and their registry-test readers served as the consumer.
- Severity: D1, D2, D3, D4 and D8 are MEDIUM, because each is a wrong value or behaviour in an offline output with no
  verdict change, reachable by a direct call. D5, D6 and D7 are LOW (dead code or path).
- D4: the defect is the named-fault expectation on blank inputs. The bounds 0.65/0.90 themselves have no citation, and
  the area file says "domain value needs a source" for them. I did not rule on the numbers.
- D8 cites `trim()` as the JavaScript method. This is language knowledge, not a repo source.
- The render probes (D2, D8) replace the module-level `open` for write modes, so `main()` writes nothing to disk. The
  build_corpus probes register the module in `sys.modules`, so pydantic can resolve the postponed annotations.

## Pre-existing changes preserved
At the start, `git status --porcelain` was empty. During the session the parallel row T-AUD-776's untracked files
appeared (`progress_notes/T-AUD-776.md`, `areas/T-AUD-776.md`, `probes/T-AUD-776/`), and T-AUD-776 then committed them.
I did not touch them.

## Rollback
Delete the untracked paths: `audit/logic_20261213/areas/T-AUD-777.md`, `audit/logic_20261213/probes/T-AUD-777/`,
`apps/wired/audit_tasks/progress_notes/T-AUD-777.md` and `apps/wired/audit_tasks/results/RESULT_T-AUD-777.md`. No
tracked file changed.

## Remaining risks or uncertainties
- D6 assumes the master CSV and the Jaeger blueprint were not meant to be committed. If they live outside the clone by
  design, D6 is a documentation defect only.
- D3 is reachable only by a direct `classify_case` call. The tracked corpus's one blank-family case (`case_011`) is
  kept by the sentinel rule, not by the default rule.
- No probe calls `diagnose()`, because these offline tools have no `diagnose()` path. Nothing in this area changes a
  live verdict.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 0c8c6092..HEAD
2949e5ef docs(T-AUD-776): result branch and log
52d0cb93 audit(T-AUD-776): COMLab rule files M-V logic area file, 13 defects (13 probes), note and result
```
Neither commit is mine; both are the parallel row T-AUD-776. This task made no commit.
