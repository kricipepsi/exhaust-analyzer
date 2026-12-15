# T-AUD-661 — findings recheck, slice C1 (progress note)

Task: `repo/apps/wired/audit_tasks/T-AUD-661_findings_recheck_c1_661(2).md`. Branch `audit-T-AUD-fixes-20261211`, no commit
(Cowork commits each slice at review).

## Baseline (First action, 2026-12-13T18:17Z)

- `git status --porcelain`: empty at start (a parallel slice later added `?? apps/wired/audit_tasks/progress_notes/T-AUD-662.md`).
- `git branch --show-current`: `audit-T-AUD-fixes-20261211`.
- `check_slice.py C1 | head -3`: `ERROR findings_C1.csv missing`.
- `grep -cE "^\| (F-C1-[0-9]+) \|" audit/FINDINGS.md`: `22`.
- Preconditions: `checked`, no `MISSING` line.

## Readiness

- (a) Starting state matches the task: clean tree, branch `audit-T-AUD-fixes-20261211`, csv missing, 22 F-C1 rows (commands above).
- (b) The gate fails for the intended reason: `check_slice.py C1` prints `ERROR findings_C1.csv missing` (exit 1).
- (c) Decisive expected value derived independently: `grep -cE "^\| (F-C1-[0-9]+) \|" audit/FINDINGS.md` = 22 and the
  report's tail line `findings: H=9 M=10 L=3` (9+10+3 = 22), which equals P0 = 22 in `SLICES["C1"]`.
- (d) No contradiction or missing decision prevents the work. The original probes `audit/scratch/C1/` still exist and
  are unchanged since they were tracked (`git log --oneline -- audit/scratch/C1` → only `8bbbdb98`), so R4's "re-run the
  report's probe" is possible for 21 of 22 findings; F-C1-22 uses the lab's own suite, as the report did.
- (e) Teach-back: I write `audit/recheck_20261213/findings_C1.csv`, one row per F-C1 finding in FINDINGS.md order, each
  with a verdict that comes from re-running today's evidence, plus probes for the residuals. The decisive check is
  `check_slice.py C1` printing `OK slice C1: 22 findings;`.

## Assumptions worked past

- A1. A finding whose cited claim was formally amended (ADR-0007 amendment, T-COMA-17) but whose stated defect still
  reproduces is `PARTLY`, not `FIXED`: the stated symptom is still observable, and T-AUD-669 decides whether the
  amendment closes it. Applies to F-C1-13. (Context: "when the evidence is thin, say PARTLY".)
- A2. F-C1-16 names the v1 path (`USE_V2_REGISTRY=0`). That path was retired (7753c074, T-AUD-148), so the verdict is
  `OBSOLETE`, and `fix_commit` records both the earlier fix (9f27f639) and the retirement.
- A3. Where the original scratch probe still passes and the code carries a fix marker, the evidence is the scratch
  probe re-run; a new probe in `probes_C1/` is written only where a residual needs a measurement the scratch probe
  does not make (R4: "one file per finding" is read as "per finding that needs a probe").
- A4. The scratch suite is the report's own probe set. Re-run today
  (`pytest audit/scratch/C1 -q -p no:cacheprovider -rA --tb=line`): **5 failed, 37 passed, 2 skipped**. In October it was
  43 failed, 1 passed. The 2 skips are F-C1-15 cases that the schema now rejects. That rejection is the fix.
- A5. `impl_guard` refused a throwaway generator under `C:/4DApp/recheck/` (outside Files to touch), so the csv was
  written by Python `csv` from stdin. A single ~100-line stdin command failed in the shell layer with
  `unexpected EOF while looking for matching '` (each row parsed alone), so the rows went in two runs: write, then
  append. Same module, header and line ends (`\n`, 0 CR bytes).

## Work log

1. First action and Preconditions: as expected (Baseline).
2. Re-ran all 44 scratch probes. The 5 failures are F-C1-21 (KeyError: PID removed), F-C1-2 (3 unrouted states),
   F-C1-11 (SINGLE_POINT), F-C1-13 (INVALID still a fault) and F-C1-16 (aggregator has no `use_v2_registry`).
3. Read the router, aggregator and shim today. Fix markers name each F-C1 id. Fix commits are from
   `git log --oneline --grep="F-C1"` and `--grep="T-COMA-6)"`, `"T-AUD-4a"`, `"T-AUD-148"` and `"T-AUD-1a"`.
4. Six residual probes in `audit/recheck_20261213/probes_C1/`: F-C1-2, 6, 8, 11, 13 and 16. ruff and ruff S are clean.
   The first F-C1-6 probe matched `VVT_HISTORY` (a routing tag) as "vvt". It now tests `vvt_equipped`, and the result
   is False.
5. Wrote the csv and ran Verification.

## VERIFICATION GATE

- Step 1: `timeout -k 5 60 $PY -I -B audit/recheck_20261213/check_slice.py C1 | tail -3` →
  `OK slice C1: 22 findings; FIXED 16, OBSOLETE 1, PARTLY 5`, exit 0. The previous decisive failure
  `ERROR findings_C1.csv missing` is gone.
- Row order: the csv ids equal `F-C1-1..F-C1-22` in FINDINGS.md order (`True`), and there are 0 CR bytes.
- Step 2: `git status --porcelain`. Mine: `?? apps/wired/audit_tasks/progress_notes/T-AUD-661.md`,
  `?? audit/recheck_20261213/findings_C1.csv`, `?? audit/recheck_20261213/probes_C1/`, and the RESULT (written next).
  Parallel slices, left alone: `progress_notes/T-AUD-662.md`, `T-AUD-664.md`, `probes_C2_C4/`, `probes_C5_C6/`.
  Outside the listed parallel set, not mine and left alone (Cowork's): ` M apps/wired/audit_tasks/DISPATCH.md`,
  ` M apps/wired/audit_tasks/PROGRESS.md`, `?? apps/wired/audit_tasks/T-AUD-680_accuracy_baseline_680(2).md`,
  `?? apps/wired/audit_tasks/authoring/T-AUD-680.author.md`.

## CODE REVIEW

- Scope: 6 probe scripts (read-only on the app). `py -m ruff check` and `--select S`: `All checks passed!`
- Each probe calls the production path (`LabPipelineAggregator().process`, fatal gates off) through the October
  builders, or reads module source with `inspect`. None of them writes to disk.
- Probe defect found and fixed: F-C1-6 "vvt" substring false positive (step 4). No probe asserts; the decisive output
  is printed and quoted in the csv `evidence`.
- No app code, docs, FINDINGS.md or ledger edited (R6).

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + recheck + csv + verification | 2026-12-13T18:17:44Z | 2026-12-13T18:28:53Z | 11.2 | ABSENT |
| note + RESULT (finish line) | 2026-12-13T18:28:53Z | 2026-12-13T18:29:55Z | 1.0 | ABSENT |

Minutes from a `datetime` difference of the two `date -u` reads. Stop rule 60 min: not reached.
