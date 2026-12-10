# T-AUD-368 progress note: lean ghost survey

Task: `repo/apps/wired/audit_tasks/T-AUD-368_lean_ghost_survey_368(2).md` (plan: NONE, read-only survey).

## Readiness

- (a) Starting state matches: `git status --porcelain` printed nothing; branch `audit-T-AUD-368`; HEAD
  `190ad92ac9d4eb316f87538dac904534a5efee63`. The First action printed four lines. The two lean lines match P2:
  `CSV-068 10 0.08 15.2 0.3 35 ["P0171"] LC-002` and `YAML-CSV68 10 0.08 15.2 0.3 35 ["P0171"] LC-002`. Preconditions
  printed `checked` with no `MISSING` line.
- (b) The "test" here is the engine result on the two lean cases: P1 says the oracle is `LC-002` and the engine gives
  `NF-002`. The intended reason to confirm: the gas is NORMAL_OPERATION (T-AUD-369), so LC-002 (GATING
  `LEAN_MIXTURE`) cannot fire, and NF-002 (GATING P0171 `any_match`) wins.
- (c) Independent expected values, from the rule rows before any probe: MF-001 on P0300 with healthy gas = base
  0.851 + 0.05 (DTC SUGGESTIVE) = 0.901. MF-004 = 0.6 + 0.10 + 0.05 + 0.05 = 0.80, clamped to ceiling 0.70. So MF-001
  wins on score. Lean: LC-001 = 0.85 + 0.05 (P0171 SUGGESTIVE) = 0.90; LC-002 fails its GATING chemistry row;
  NF-002 = 0.96 (ceiling 0.96). So NF-002 should beat LC-001. The probe compares these values with the engine.
- (d) No contradiction prevents the survey. Note on step 2: `git status --porcelain` lists untracked files one by one
  only if their folders are tracked. `surveys/`, `progress_notes/` and `results/` already exist, so the three files
  show as three `??` lines.
- (e) Teach-back: I write `apps/wired/audit_tasks/surveys/T-AUD-368_lean_ghost.md` with sections Q1-Q4. Each section
  answers its question with `path:line` quotes or probe commands and their output. The decisive checks are
  Verification step 1 (four `## Q` headings) and step 2 (only the three created files untracked, every Q3 edit
  restored).

## Assumptions worked past

- The task cites a "sidecar" (Routing) for fact 1. It is a reviewer file and not named for me to read. I use P0/P1 as
  given and re-measure the cases I quote.
- Probe scripts go in `C:/4DApp/recheck/T-AUD-368/`, outside the clone (AGENTS.md § Environment). They are not
  deliverables.
- "Build the payload the way run_suite.py does": I call `v7.load_corpus.row_to_raw_inputs(row)` and
  `wired.composition.diagnose(raw_inputs, enable_fatal_gates=(tag == "invalid"))`, the same calls as `run_suite.py`. To see the
  registry payload and diagnostics, I wrap `registry.integration_shim.route_case_with_diagnostics`, the function
  that `comlab/core/fault_atlas_router.py:316` calls.

## Readiness outcome

- (b) confirmed by probe: CSV-068/YAML-CSV68 `winner: NF-002` 0.96; LC-002 `prune=('chemistry', 'gas_lab_state')`.
- (c) confirmed: MF-001 raw 0.901, MF-004 0.7, LC-001 0.9, NF-002 0.96, all as derived from the rows.

## Work log

- One probe error: the first (b) run (`20261210_101227`) had `passes_cases: []`. The rule-set schema rejected it and
  all cases crashed. I restored the file and fixed the variant; the rerun is `20261210_101309`.
- I stopped one over-broad `find /` (background task) and reran it scoped to `/c/4DApp`.
- I recounted the a1 movement from results.json (22 PASS→FAIL, 25 FAIL→FAIL, 3 FAIL→PASS) and corrected the survey.

## VERIFICATION GATE

| step | command | expected | actual | verdict |
|---|---|---|---|---|
| 1 | `grep -n '^## Q' apps/wired/audit_tasks/surveys/T-AUD-368_lean_ghost.md` | four lines `## Q1`..`## Q4` | `19:## Q1`, `62:## Q2`, `93:## Q3`, `138:## Q4` | PASS |
| 2 | `git status --porcelain` | the three created files as `??`, nothing else | the progress note, the RESULT and the survey as `??`; `git diff --stat` empty | PASS |

Verdict: CLEAN. No `.py` file in the clone was touched, so ruff, pyright and the test suites are not in scope (NOT RUN
by design).

## CODE REVIEW

- Scope: no tracked file changed (`git diff --stat` empty). Every Q3 edit was restored with `git checkout --`.
- The survey states values only from printed output. Unsettled points are marked `OPEN:` with a command.
- Out of scope respected: no fix authored. ERR-MF-008 and the router lifts (T-AUD-364) are only linked.
- Verdict: CLEAN.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → finish | 2026-12-10T09:07:40Z | 2026-12-10T09:20:58Z | 13 | ABSENT (no context meter available) |

Minutes computed with `date -u -d` arithmetic. Stop rule 50 min not reached.
