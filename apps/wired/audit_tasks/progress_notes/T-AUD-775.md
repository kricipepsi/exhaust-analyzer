# T-AUD-775 progress note

Task: `repo/apps/wired/audit_tasks/T-AUD-775_logic_audit_registry_rules_a_775(3).md` (plan: NONE).

## Baseline (First action, 2026-12-14T11:15:26Z)

`git status --porcelain`: `?? apps/wired/audit_tasks/progress_notes/T-AUD-774.md` (a parallel row's note; left alone). Branch
`audit-T-AUD-fixes-20261211`. `BASE` = `2837fc68`. `check_area.py T-AUD-775 --list | wc -l` = `9`.
Preconditions: `checked`, no `MISSING` line.

## Readiness

- (a) Starting state matches: branch `audit-T-AUD-fixes-20261211`, 9 in-scope files, only a parallel row's untracked note in
  `git status`. BASE `2837fc68` differs from the pin sha `b2f3636c`, but `git diff --stat b2f3636c HEAD -- labs/comlab/registry/schema_v2.py labs/comlab/registry/rules/`
  is empty. `wc -l` gives 2018 lines, not 2025: 7 of the 8 JSON files have no final newline (`tail -c1` = `7d`), so
  `wc -l` misses one line in each; 2018 + 7 = 2025 = P1. SOFT: no stop.
- (b) Red state: `areas/T-AUD-775.md` does not exist, so `check_area.py T-AUD-775` cannot print the OK line. The gate fails
  for the intended reason.
- (c) Decisive expected value, derived independently: the checker must print `9 modules read` (9 = the `--list` count).
  For L1 class 4: GASLab emits `ChemicalSignature.SAMPLE_INVALID` only with `SampleValidity.INVALID`
  (`labs/gaslab/gaslab/rule_engine.py:313,317,450,481`), and the shim blanks chemistry on INVALID
  (`integration_shim.py:621`), so `EF-005` (GATING `SAMPLE_INVALID`) must be pruned on `chemistry` for every GASLab output.
- (d) No contradiction prevents the work.
- (e) Teach-back: I write `audit/logic_20261213/areas/T-AUD-775.md` (9 modules read, L1 ruled, defects with class, location,
  severity and probe) and one probe per reproduced defect under `probes/T-AUD-775/`. The decisive check is
  `check_area.py T-AUD-775` printing `OK area T-AUD-775: 9 modules read, ...` with exit 0, and the red demo printing
  `ERROR missing module` with exit 1.

## Assumptions worked past

- P1 line count: see readiness (a). The files are unchanged since the pin sha, so P1 holds.
- `EF-005` dead gate has the same root cause as T-AUD-672 D6 (shim side). I record the rule-side location in this row and
  name D6 in the summary, so the T-AUD-679 merge can dedupe.
- The `schema_v2.py:239` lead that T-AUD-672 handed to this row (no `base_weight <= confidence_ceiling` check, extra
  `DTCRoutingTag` members) is ruled here.
- GASLab reachability of a chemistry state is T-AUD-673's area. I rule a rule "unfirable" only where the GASLab code
  path proves it (SAMPLE_INVALID); a state that a 243-point in-box sample did not emit is not called dead.
- Sweeps ran from scratch scripts outside the clone (`C:/4DApp/recheck/scratch/T-AUD-775_*.py`); they write no file.
- HEAD moved during the row from `2837fc68` to `00648c3c` (Cowork commits for T-AUD-723/774/776/777, by
  `git log --oneline 2837fc68..HEAD`). `git diff --stat 2837fc68 HEAD -- labs/ apps/` shows only audit notes and results,
  so no in-scope file changed. The area header records `00648c3c`.
- No commit: earlier audit rows on this branch were committed by Cowork ("committed by Cowork" in `git log`), and the
  Deliverables name no commit or push.

## Findings (summary)

L1 CONFIRMED (D1, D2). Defects: D1 EF-005 dead on SAMPLE_INVALID (class 4, HIGH; rule-side twin of T-AUD-672 D6);
D2 EF-004 fires with no P0606, gas-only UI verdict `ecu_fault` 0.9 (class 1, HIGH); D3 EF-003 DTC set omits P0118/P0205/P0206
(class 1, MEDIUM); D4 CT-006 DTC gate skips P0015-P0020 (class 1, MEDIUM); D5 CT-005 description vs P0024/P0025 (class 1,
LOW); D6 solo-survivor check per file, not per group (class 1, MEDIUM); D7 no `base_weight <= confidence_ceiling` (class 5,
MEDIUM); D8 DTCRoutingTag mirror 19 vs 17 (class 5, LOW). All 8 have probes. Full table:
`audit/logic_20261213/areas/T-AUD-775.md`.

## VERIFICATION GATE

- Step 1: `OK area T-AUD-775: 9 modules read, 8 defects (8 reproduced, 0 unreproduced)`, `exit=0`. The previous failure
  (no area file) is gone.
- Step 2 (red demo): `ERROR missing module labs/comlab/registry/schema_v2.py`, `exit=1`.
- Step 3: `git status --porcelain` shows this row's 3 paths (`progress_notes/T-AUD-775.md`, `areas/T-AUD-775.md`,
  `probes/T-AUD-775/`) plus `progress_notes/T-AUD-778.md` and `probes/T-AUD-778/` of a parallel row, left alone. The RESULT
  file is added after this run.

## CODE REVIEW

- `py -m ruff check audit/logic_20261213/probes/T-AUD-775/*.py`: `All checks passed!`; `--select S`: `All checks passed!`.
- `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe audit/logic_20261213/probes/T-AUD-775/*.py`: `0 errors, 0 warnings`.
- Each probe was run alone first: all 8 print `REPRO D<n>` and exit 0. They write no file, open no network, and each
  takes well under 2 min.
- R7: no engine, lab, UI, corpus, charter, checker or ledger file edited.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to finish line | 2026-12-14T11:15:26Z | 2026-12-14T11:32:40Z | 17 | ABSENT |
