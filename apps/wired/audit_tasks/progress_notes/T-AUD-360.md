# T-AUD-360 progress note

## Readiness
(a) Starting state matches: `git status --porcelain` empty; branch `audit-T-AUD-360`; HEAD 0058f6db; newest run `20261210_015135` (made after T-AUD-362 was accepted). CASE-012/CASE-036/EXT-205 print `EL-001 0.951 [('LC-001', 1.0)]` and CSV-068 prints `NF-002 0.96 []`, which equals P0/P1. Preconditions printed `checked` with no MISSING line.
(b) This row has no test (read-only survey). The failure under study is the three v7 cases reporting EL-001 instead of a lean rule, and the First action output above reproduces it.
(c) Decisive expected values: P0/P1 are pinned by the task. I derive them again from the engine diagnostics (Q1), not from results.json.
(d) No contradiction: R2 forbids edits and commits, and Files to touch lists exactly the three created files.
(e) Teach-back: I write a survey that answers Q1-Q4 (engine scores, winner choice, router lifts, ghost DTC cases), each answer with a path:line quote or command output, and unsettled points marked `OPEN:`. Decisive check: `grep -n '^## Q'` shows four headings, and `git status --porcelain` shows only the three new files.

## Assumptions worked past
- Run currency: First action asks for a run "from audit-T-AUD-362 or later". The run folder holds only results.json, with no branch stamp. Its timestamp 20261210_015135 is after the T-AUD-362 ledger commit (63d83250), and it reproduces P0/P1 exactly, so I did not run run_suite again.
- The Context says "LC-002 should fire". That is a hypothesis to test, not a defect in the task, so it is not a stop. The survey shows that LC-002 is pruned on its GATING `LEAN_MIXTURE` row.
- Probes ran as inline stdin scripts (`python.exe - <ids>`), so they created no file and R2 holds.

## Probes (summary; both run from `apps/wired`, `PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe - CASE-012 CASE-036 EXT-205 CSV-068 YAML-CSV68`, exit 0)
- Both use the run_suite.py:19-31 sys.path bootstrap, read rows from `v7.load_corpus.DEFAULT_CSV_PATH`, and call `diagnose(row_to_raw_inputs(row), enable_fatal_gates=False)`.
- Probe A wraps `registry.integration_shim.route_case_with_diagnostics` (prints scored_rules[:8] and winner_rule_id), `FaultAtlasRouter.route` (prints symptom, prior, discriminator weight, routing tags, delta flag) and `DeltaEngine.apply_rank_score` (prints any delta lift).
- Probe B captures the shim payload. For EL-001/LC-001/LC-002/LC-003/NF-002 it prints each evidence row with its satisfied flag, `_gating_passes`, `_score_rule_raw`, `_strict_support`, `_score_rule`, corroboration and the prune attribution. It also prints the C3/C4/C5/C6/C9 states.
- Incident: my first probe attempt hung, because a stray `cat > /dev/null` before the heredoc waited on stdin. I stopped it with TaskStop. It wrote nothing (git status was clean afterwards).

## Findings (headline)
- Q1/Q2: the gas lab state is `TIMING_RETARDED`, so LC-002's GATING LEAN_MIXTURE row fails. EL-001 (0.851+0.05+0.05 = 0.951) beats LC-001 (0.85+0.05+0.05 = 0.95) on base_weight alone. The evidence tie-break does not promote LC-001 (gap 0.001 is not exact; corroboration count 1 < 2).
- Q3: the routing-tag discriminator (`LEAN_HISTORY` → lean_condition, +0.10, clamp 1.0) lifts LC-001 from 0.95 to 1.0. The symptom prior is skipped (empty symptom) and the delta step is off. `_reported_fault_score` keeps EL-001 at 0.951.
- Q4: NF-002 passes all 7 GATING rows (CO 0.08 ≤ 0.1). The cases expect LC-002, which conflicts with their own conclusion `Ghost_Lean_DTC_False_Trigger`.
- OPEN: why GASLab emits TIMING_RETARDED for near-stoichiometric gas (settling command in the survey Q1).

## VERIFICATION GATE
```
$ grep -n '^## Q' apps/wired/audit_tasks/surveys/T-AUD-360_lean_vs_exhaust.md
22:## Q1
84:## Q2
118:## Q3
162:## Q4
$ git status --porcelain
?? apps/wired/audit_tasks/progress_notes/T-AUD-360.md
?? apps/wired/audit_tasks/surveys/T-AUD-360_lean_vs_exhaust.md
```
Step 1: four headings, as expected. Step 2 is pre-RESULT here; the RESULT records it again after the RESULT is written. Expected success: only the created files. Previous decisive failure (an edited code, rule or case file) is absent: no ` M` line.

## CODE REVIEW
- No code, rule, case or register file changed (git status shows only `??` for the created files). No commit made (R2).
- Cited line numbers checked with `sed -n <n>p` against HEAD 0058f6db: fault_atlas_router.py 106-115, 316, 364, 431, 445, 447-457, 459, 524; integration_shim.py 133-139, 223-243, 1133-1141, 1174-1206 (1183-1184, 1194-1201), 1209-1231; exhaust_leak.json:37; lean_condition.json:45,65; no_fault.json:115,127-131; crosscheck_comlab.csv:347; labs/gaslab/wiki/03_five_gases_reference.md:60.
- Every score in the survey was printed by a probe, except LC-003 after the lift (0.9) and the CK0544 band effect. Both are marked in the survey as derived, not printed.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → finish | 2026-12-10T01:05:38Z | 2026-12-10T01:14:55Z | 9 (9 min 12 s to the verification clock read, computed with `date -d` arithmetic) | ABSENT (no context meter available to the session) |
