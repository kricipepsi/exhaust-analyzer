# T-AUD-667 progress note: findings recheck slice D3_R0

## Readiness
- (a) Starting state matches: `git status --porcelain` showed only parallel-slice files; branch `audit-T-AUD-fixes-20261211`; HEAD `0af233be`; check_slice.py printed `ERROR findings_D3_R0.csv missing`; grep count `27`. Preconditions printed `checked`, no MISSING.
- (b) The "test" is check_slice.py; it fails now for the intended reason (csv missing).
- (c) Decisive expected value derived independently: FINDINGS.md rows R0-1..6 (6) + R1-L1 (1) + F-D3-1..20 (20) = 27 = check_slice P0.
- (d) No contradiction blocks the work.
- (e) Teach-back: write one csv row per D3_R0 finding with today's verdict, location and reproduced evidence, plus one probe per finding where a probe is needed. The decisive check is `check_slice.py D3_R0` printing `OK slice D3_R0: 27 findings;`.

## Assumptions worked past
- The D3 audit scripts (`audit/scratch/D3/*.py`) write into tracked `audit/scratch/D3/out/`. I ran copies under `C:/4DApp/recheck/T-AUD-667/D3/` with `ROOT = "C:/4DApp/repo"` and `PYTHONUTF8=1` (cp1252 stdout crashed them). Their output is evidence; tracked files are untouched.
- `paths.py` did not finish in 110 s on Windows (exit 124, one `git check-ignore` per path). Path findings use direct `test -e` / grep probes instead.
- Note written after the first probe file (R0-4.py) was created; no gated write was refused.
- `impl_guard` refused a Write of a probe generator under `C:/4DApp/recheck/T-AUD-667/` (not in Files to touch). I dropped the generator and wrote each probe directly in `probes_D3_R0/`.
- A Bash heredoc that held the csv rows failed in the shell layer (`unexpected EOF while looking for matching quote`, at line 46 on both attempts). Workaround inside the write scope: the Write tool put the 27 rows as JSON into `findings_D3_R0.csv`, then a `python -c` one-liner read that JSON and rewrote the file with `csv.writer(lineterminator="\n")`. The final file is a plain csv: header P1, 27 rows, no CR.
- Verdict rule for a doc finding with several anchors: FIXED only when every anchor the report names is gone. Otherwise PARTLY, and the note names the parts that remain (task Context: when evidence is thin, say PARTLY).
- R1-L1 is judged on the local AppTest reproduction (F-C5-1 probes). The live Render app was not checked (no live web).

## Probes
One file per finding in `audit/recheck_20261213/probes_D3_R0/` (27). Each probe is read-only; run it from the repo root with `PYTHONUTF8=1 C:/4DApp/.venv/Scripts/python -B <probe>`. R0-4 hides opentelemetry with a meta-path finder and runs `apps/wired/tests/test_tracing.py`. R1-L1 re-runs `audit/scratch/C5/test_c5_probes.py -k test_f1_`. F-D3-12 re-runs `audit/scratch/D3/launcher_probe.sh` with Git Bash. A bare `bash` resolves to the WSL stub on this host.
The D3 audit scripts, rerun from the copy in `C:/4DApp/recheck/T-AUD-667/`, gave: rules.py `sides not found: 22`; ledgers.py sections A, A2, F and G empty; paths.py NOT RUN to completion (exit 124 at 110 s).

## VERIFICATION GATE
- Step 1: `timeout -k 5 60 $PY -I -B audit/recheck_20261213/check_slice.py D3_R0 | tail -3` → `OK slice D3_R0: 27 findings; FIXED 11, PARTLY 7, STILL_PRESENT 9` (exit 0). The earlier decisive failure, `ERROR findings_D3_R0.csv missing`, is gone.
- Step 2: `git status --porcelain` shows only this row's files (`apps/wired/audit_tasks/progress_notes/T-AUD-667.md`, `audit/recheck_20261213/findings_D3_R0.csv`, `audit/recheck_20261213/probes_D3_R0/`) plus parallel-slice files (`progress_notes/T-AUD-668.md`, `probes_P1-P5/`). There is no tracked modification and no `__pycache__`.
- `py -m ruff check audit/recheck_20261213/probes_D3_R0/` → `All checks passed!`

## CODE REVIEW
- Scope: 27 read-only probe scripts and 1 csv. No app code, doc or ledger was edited (R6).
- `ruff --select S`: 11 findings (S602 x4 `shell=True`, S603 x3, S607 x4). Every command is a constant string in the probe (git, test, bash on a tracked audit script) and takes no outside input. These are accepted for read-only audit probes and are not fixed.
- The probes print counts only for the Firecrawl and AIzaSy keys, never a key value.
- Probe corrections made during the run: F-D3-3 first matched a commit column that holds `pending` (rows :32 and :35 are `done`), so it now checks the status column only. F-D3-1 had a pathspec that cmd.exe could not parse. F-D3-12 ran WSL bash. F-D3-19 had a `test -e` chain that cmd.exe could not run. All four were re-run after the fix.
- Residual risk: a FIXED verdict on a doc finding rests on the report's named anchors. paths.py did not complete, so unnamed dangling paths (F-D3-19's long tail) were not re-censused.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action, read task and reports | 2026-12-13T18:36:42Z | 2026-12-13T18:44Z | 7 | ABSENT (no context meter in this session) |
| D3 script reruns, evidence, probes | 2026-12-13T18:44Z | 2026-12-13T19:13Z | 29 | ABSENT |
| csv, verification, note, result | 2026-12-13T19:13Z | 2026-12-13T19:17Z | 4 | ABSENT |
| total | 2026-12-13T18:36:42Z | 2026-12-13T19:16:42Z | 40 (computed with `date -u +%s` arithmetic) | ABSENT |

The phase boundaries inside the session are approximate: the clock was read only at the first action, 19:02, 19:07 and 19:16. The total is computed. Stop rule: 60 min, not reached.
