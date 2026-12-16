# T-AUD-974 — progress note

Task: `apps/wired/audit_tasks/T-AUD-974_misfire_pair_widening_974(3).md` (plan: REQUIRED). Skill loaded:
`writing-4dapp-python-code`. This is the plan pass: no clone file is edited except this note and its `.blocker.json`.

## Baseline (First action, Preconditions, Verification 1-2 on base)

```
$ cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD
audit-T-AUD-fixes-20261211
ba7ed928                                   # BASE (git status: no line)
# Preconditions: no MISSING line, then
1
1
# Verification 1 (base): no tests ran in 0.18s          (file absent)
# Verification 2 (base): 504 passed, 1 skipped, 4 deselected in 37.72s
```

P4 names base `3300c09d`; HEAD is `ba7ed928`, its child, which only registers this task
(`git diff --stat 3300c09d HEAD -- labs/gaslab` prints nothing). The suite count matches P4. BASE = `ba7ed928`.

P1-P3, P5-P7 checked with their own commands: all literals are where the task says (ontology 135-144, 159-168,
collision rule 37-54, masking rule 56-62; wiki lines 55 and 65; ledger line 113).

## Readiness challenge

- (a) Starting state matches: branch `audit-T-AUD-fixes-20261211`, clean tree, preconditions `1`, `1`, suite 504/1/4.
- (b) The NEW cases fail for the intended reason (simulated on BASE, `recheck/t_aud_974/sim.py`): (b) is
  `IGNITION_MISFIRE` on base (masking has no co cap), (c) is `INCOMPLETE_COMBUSTION` on base (rich arm needs λ < 1.0,
  co > 1.0). The redispatch writes the test file first and records the real red lines.
- (c) Independently derived: λ_chem(b) = 0.939, (c) = 1.008, (d) = 1.047, r4a = 1.112, r4d = 1.142 (Brettschneider via
  `gaslab.brettschneider.lambda_chem`); these equal the task's values. With R1+R2+R3 simulated: a → IGNITION, b → RICH,
  c → RICH, d → INCOMPLETE_COMBUSTION, r4a/r4d → INCOMPLETE_COMBUSTION, r4c → RICH, on NARROWBAND and WIDEBAND.
- (d) No hard contradiction. Two soft findings (blocker JSON, below): EGR_STUCK_OPEN / RICH_MISFIRE has no resolving
  rule; the widened RICH box reaches modest-HC λ ≥ 1.0 readings through bound matching at CO > 5 %.
- (e) Teach-back: widen the two misfire boxes per R1, cap the masking rule at the IGNITION co max and open the
  collision rich arm to co > 0.5 and (λ < 1.0 or λ < 1.19 with hc > 1000), so the overlap has one winner. The
  decisive check is the new test file: (b) and (c) red on BASE and green after, (d) stays non-RICH, and the three
  mutants each turn one case red.

## Assumptions worked past

- BASE is `ba7ed928`, not P4's `3300c09d` (child commit, no gaslab change; suite count identical).
- "R6" sits between R3 and R4 in the task; I read it as a binding ruling like the others.
- The collision-rule `description:` text in the YAML says "CO > 1.0 %"; I update it with the key (it would be stale
  otherwise). Same for the masking-rule description (adds the co cap). Both are in the R2/R3 grammar blocks.
- Soft findings 1 and 2: see `T-AUD-974.blocker.json` and § Choices below.

## Plan

### Approach

1. **Red first.** Create `labs/gaslab/tests/unit/test_t_aud_974_misfire_pair.py` (R5), run it on BASE, record the
   failing case ids in this note.
2. **R1, ontology** (`gas_lab_ontology.yaml`), four lines, each keeps its comment head, replaces the stale part,
   appends `; T-AUD-974`:
   - `IGNITION_MISFIRE.co`: `max: 2.6`, `# wiki: GAS_WIKI §7.4 — CO 0–2.6 % (closed-loop catalyst car chases the O₂); T-AUD-974`
   - `IGNITION_MISFIRE.co2`: `max: 14.0`, `# wiki: GAS_WIKI §7.4 — below the 14.5–15.5 % baseline; T-AUD-974`
   - `RICH_MISFIRE.co`: `min: 0.5`, `# wiki: GAS_WIKI §7.6 — > 0.5 % (0.5–1.5 % one-cylinder rich leak); T-AUD-974`
   - `RICH_MISFIRE.lambda`: `max: 1.19`, `# wiki: GAS_WIKI §7.6 — NDIR analyser can read λ 0.89–1.19; T-AUD-974`
3. **R2, grammar** (`collision_rule`): `rich_co_min: 0.5` (comment `CO > 0.5 %; T-AUD-974`); NEW
   `rich_lambda_ndir_max: 1.19  # wiki: GAS_WIKI §7.6 — NDIR analyser can read λ 0.89–1.19 (HC-gated); T-AUD-974`;
   NEW `rich_ndir_hc_min: 1000  # wiki: GAS_WIKI §7.6 — HC high (> 1000 ppm); T-AUD-974`. Description updated.
4. **R2, code** (`rule_engine._definitive_match`, collision rich arm):
   ```python
   lchem = lambda_chem(reading)
   if (
       (
           lchem < collision.get("rich_lambda_max", 1.0)  # wiki: GASWIKI-05 FAULT_RICH_MISFIRE — λ < 1.0
           # T-AUD-974 (963-Q10): NDIR under-reads HC, so a rich misfire can read λ up to 1.19, only with HC high
           or (
               lchem < collision.get("rich_lambda_ndir_max", 1.19)  # wiki: GAS_WIKI §7.6 — NDIR λ 0.89–1.19
               and reading.hc > collision.get("rich_ndir_hc_min", 1000)  # wiki: GAS_WIKI §7.6 — HC > 1000 ppm
           )
       )
       and reading.co > collision.get("rich_co_min", 0.5)  # wiki: GAS_WIKI §7.6 — CO > 0.5 %
   ):
   ```
5. **R3, code** (masking rule): add one condition
   `and reading.co <= faults["IGNITION_MISFIRE"]["signature"]["co"]["max"]` read through `.get(..., 2.6)` chains in
   the file's style, comment `# T-AUD-974 R3: above the IGNITION co max (GAS_WIKI §7.4 CO 0–2.6 %) a rich misfire, not masking`.
6. **R4, tests** (exact edits, nothing else):
   - `test_t_aud_673_d2_collision_rich_gate.py::test_c1f…`: reading `hc=2000, co=1.0` → `hc=2500, co=0.5`
     (λ 0.983, so both λ gates stay open and the strict `co > 0.5` is the only thing that keeps it out);
     assertions `reading.co == 0.5`, `lambda_chem(reading) < 1.0`, `chem != RICH_MISFIRE`; docstring and test name
     move 1.0 → 0.5 (`test_c1f_high_hc_rich_at_co_exact_0_5_is_not_rich_misfire`). Simulated: co 0.5 → POA_SIGNATURE,
     co 0.51 → RICH_MISFIRE. Module docstring's "CO > 1.0 %" line → "CO > 0.5 % (T-AUD-974)".
     r4a, r4c, r4d, r4b, c1e, c1g: unchanged (simulated green).
   - `test_audits_filtering_edges.py::test_egr_dilution_overlaps_are_reported`: lines 42-43 flip to
     `in overlaps` / `in uncovered` with a docstring line: T-AUD-974 RICH co min 0.5 meets the EGR co max 0.5 (the
     co == 0.5 face); `requires_dtc` keeps EGR_DILUTION_MISFIRE out of classification. Reason: the test's own
     subject is that overlaps are reported, not hidden; the pair now overlaps.
   - `test_validators.py::test_collision_audit_no_unresolved_overlaps`: REASONING_RESOLVED gains
     `("IGNITION_MISFIRE", "RICH_MISFIRE")  # T-AUD-974 R3: masking (co <= 2.6) → IGNITION; above it, collision → RICH`
     and `("COOLANT_LEAK_INTERNAL", "RICH_MISFIRE")  # coolant rule (pri-87) before collision; block_test gate`
     (same reason as its two existing COOLANT siblings; COOLANT is never bound-matched,
     `rule_engine.py:293-294`). `("EGR_STUCK_OPEN", "RICH_MISFIRE")` goes into `gate_exposed_t_aud_934`
     (soft finding 1).
7. Run Verification 1-4, the task-end gate (py_compile, ruff, ruff S, pyright on the touched .py files), the
   mutants, then commit the code commit and the docs commit.

### Choices this task leaves open

| choice | taken | rejected | why |
|---|---|---|---|
| R3 cap source | read `faults.IGNITION_MISFIRE.signature.co.max` | a new `masking_rule.co_max` key | R3 says "read from the ontology"; one value, no drift between box and rule |
| R2 HC floor | NEW key `rich_ndir_hc_min: 1000` | reuse `masking_rule.hc_threshold` | the floor is the §7.6 rich text, not the §8.4 masking text; a T-AUD on one must not move the other silently |
| R2 λ key name | `rich_lambda_ndir_max` | `rich_lambda_max_ndir` | reads as "rich arm, NDIR λ max" beside `rich_lambda_max` |
| c1f reading | hc 2000 → 2500 with co 0.5 | keep hc 2000 and loosen the λ assert | at hc 2000, co 0.5 the λ is 1.005, so `lambda < 1.0` would fail; hc 2500 keeps the assertion unchanged |
| EGR_STUCK_OPEN / RICH | `gate_exposed_t_aud_934` | REASONING_RESOLVED | no rule resolves the co == 0.5 face; `_candidate_rank` decides (soft finding 1) |
| low-HC RICH by bounds | accept, record | add a candidate filter | not an enumerated approach; R1 says no other change (soft finding 2) |
| R5 (e) edges | assert `_signature_matches` true at the edge, false 0.01 past it, edge equals the R1 value | classify() at each edge | a box edge is a bound-matching fact; classify() runs the rules first and hides it |

### Rules/gates the plan adds

1. **Masking co cap (R3).** Checked on: the 28 512-reading grid (`sweep.py`: hc 9 × co 11 × co2 8 × o2 9 × nox 4) for
   NB+cat, NB no-cat, WB+cat, and the overlap grid (`overlap.py`). Runs over: every `classify()`/`ranking` call
   reaching `_definitive_match`. False pass: a masking-pattern reading with co ≤ 2.6 that is a one-cylinder rich leak
   stays IGNITION (accepted by R3). False fail: a masking-pattern reading with co > 2.6 that is an ignition misfire on a
   non-cat car goes to cam/collision: grid shows IGNITION → RICH 56, → INCOMPLETE_COMBUSTION 2 (λ ≥ 1.19, falls to
   bounds), → CAM_TIMING_RETARDED_MAF 2 (λ 1.08–1.18, o2 ≤ 4.5; R6 order kept).
2. **HC-gated λ arm (R2).** Checked on: same grids. Runs over: readings past the collision entry gate (co > tier max,
   o2 > 2.0) that are not EXHAUST_AIR_LEAK. Band that reaches the rich arm (R6), idle, no `reading_high`, hc > 1000,
   co > max(0.5, tier): λ 1.00–1.03 any o2; λ 1.03–1.08 with o2 > 2.5; λ 1.08–1.18 with o2 > 4.5; λ 1.18–1.19 any
   o2 (the cam arms take the rest). False pass: a lean high-HC reading at λ 1.0–1.19 (e.g. an ignition misfire with
   nox ≥ 50 or o2 ≤ 3.0) becomes RICH. False fail: an NDIR rich misfire with hc ≤ 1000 stays non-RICH (accepted by R2).
3. **rich_co_min 0.5.** No-cat note: the entry gate `co > co_tier_max_no_cat 1.5` still applies, so on a no-cat car
   the arm starts at co 1.5 (unchanged rule, not in scope).
4. **Overlap winner (Goal).** Overlap grid, interior (hc > 1000, o2 > 3.0, nox < 50): IGNITION_MISFIRE or
   SAMPLE_INVALID (triangle gate) only. Faces hc = 1000, o2 = 3.0, nox = 50 (masking is strict, boxes are closed):
   CAM_TIMING_RETARDED_MAF, RICH_MISFIRE (HC arm), IGNITION_MISFIRE (bounds rank) or SAMPLE_INVALID. One winner per
   reading in every case; the face behaviour is the pre-existing strict-vs-closed boundary, not changed here.

Step-order effects: R1 changes the ontology the R4 audit tests and the R5 (e) cases read, so R1 lands before the R4
edits are run. The red run of the new file happens before R1-R3.

Whole-grid transitions (NB+cat, 1 441 of 28 512 change): INCOMPLETE_COMBUSTION → RICH 500, POA → RICH 432,
INCOMPLETE_COMBUSTION → IGNITION 245 (bounds, faces), POA → IGNITION 198 (bounds, co2 10–14 now inside),
IGNITION → RICH 56, INCOMPLETE_OXIDATION → RICH 6, IGNITION → INCOMPLETE_COMBUSTION 2, IGNITION → CAM_RETARDED_MAF 2.
New RICH by route: rule λ < 1 233, rule λ ≥ 1 hc > 1000 705, bounds λ < 1 hc > 1000 41, **bounds λ ≥ 1 hc ≤ 1000 15**
(all co 6.0: soft finding 2).

### R5 test file (n = 12)

- (a)-(d) parametrised over `DNA` (the 673 D2 DNA) and `DNA_WIDEBAND` (`dataclasses.replace(…, upstream_o2_type="WIDEBAND")`
  if the view is a dataclass, else a second literal): 4 × 2 = 8. (d) asserts `!= RICH_MISFIRE`.
- (e) 4 edges, parametrised (IGN co max 2.6, IGN co2 max 14.0, RICH co min 0.5, RICH λ max 1.19), values read from
  `load_ontology()`.
- Mutants (run on throwaway copies `C:/4DApp/recheck/t_aud_974/mut_<name>/gaslab`, pytest with that copy first on
  `sys.path`; no clone write): `nocap` → (b) red; `nohcgate` → (c) red; `allgate` → (d) red. Simulated already: each
  mutant turns exactly that case.

### Commands the redispatch runs, and the paths they write

- `pytest … tests/unit/test_t_aud_974_misfire_pair.py` (red, then green): writes nothing (no bytecode, no cache).
- Verification 1-4 as written; the full gaslab suite expects `516 passed, 1 skipped, 4 deselected` (504 + 12).
- `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath …` on `rule_engine.py` and the three
  touched tests plus the new one.
- Anti-orphan: `grep -rn "rich_lambda_ndir_max\|rich_ndir_hc_min" labs apps --include=*.py` must hit `rule_engine.py`.
- `git add` the 6 code/test/ontology paths; commit 1. `git add` note + RESULT (+ blocker JSON); commit 2.
- Writes: the 5 clone paths of § Files to touch, this note, its `.blocker.json`, `results/RESULT_T-AUD-974.md`.

### Remaining risks

- R5(d), r4a and r4d stay non-RICH only because `_candidate_rank` puts INCOMPLETE_COMBUSTION before RICH_MISFIRE.
  T-AUD-987 owns `_candidate_rank`; a change there can turn them RICH via the widened box.
- Face readings (hc = 1000, o2 = 3.0, nox = 50) in the overlap are decided by cam, the HC arm or the rank, not by R3.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| plan | 2026-12-16T08:46:58Z | 2026-12-16T08:52:43Z | 5 | ABSENT |

PLAN READY

---

# Redispatch (plan: APPROVED, `corrections/T-AUD-974_plan_correction_1.md`)

Start 2026-12-16T09:27:18Z. HEAD `68b768b8` (Cowork's approval commit, child of BASE `ba7ed928`); `git status
--porcelain` empty. The correction has no `### Plan-time digest ###` table, so no digest recheck.

## Readiness challenge (redispatch)

- (a) Starting state matches: branch `audit-T-AUD-fixes-20261211`, HEAD `68b768b8`, clean tree; the gaslab files are
  as at BASE (`git diff --stat ba7ed928 HEAD -- labs/gaslab` empty).
- (b) Red run comes first (below): (b), (c), (e) and (f) must fail on the base code for the reasons in the plan; (a)
  and (d) pass on base (they guard against regressions, not new behaviour).
- (c) Independently derived: (f) = hc 300, co 6.0, co2 6.0, o2 4.5, nox 30, λ 1.005, `sample_validity` VALID
  (one of the plan's 15 grid readings; the others at o2 6.0 are EXTERNAL_O2_SUSPECT, so not chosen). Simulated
  base-code-with-R1 label RICH_MISFIRE; with the S2 filter it must not be.
- (d) No contradiction: S1 and S2 are ruled; the S2 filter goes in `_matching_fault_candidates` (rule_engine.py, in
  scope), reads only `rich_lambda_max` and `rich_ndir_hc_min`.
- (e) Teach-back: widen both misfire boxes (R1), cap masking at the IGNITION co max (R3), open the rich arm with an
  HC-gated λ < 1.19 (R2), and drop a bound-matched RICH_MISFIRE at λ ≥ 1.0 with hc ≤ 1000 (S2). The decisive check is
  the new 14-case file: (b), (c), (f) red on base and green after, plus four in-memory mutants each turning its case red.

## Assumptions worked past (redispatch)

- Mutants run in memory (stdin script, monkeypatched function / patched dict), per the correction.
- `<base>` for the RESULT log line is `68b768b8` (the approval commit that holds the plan); BASE for the code is
  `ba7ed928`.

## Red run (new file, before any production edit, code at HEAD 68b768b8)

```
FAILED …::test_b_global_rich_misfire_above_ignition_co_max_is_rich_misfire[narrowband]   (got IGNITION_MISFIRE)
FAILED …::test_b_global_rich_misfire_above_ignition_co_max_is_rich_misfire[wideband]
FAILED …::test_c_ndir_under_read_rich_misfire_is_rich_misfire[narrowband]                (got INCOMPLETE_COMBUSTION)
FAILED …::test_c_ndir_under_read_rich_misfire_is_rich_misfire[wideband]
FAILED …::test_e_r1_bound_edges[IGNITION_MISFIRE-co-max-2.6] / [IGNITION_MISFIRE-co2-max-14.0] /
       [RICH_MISFIRE-co-min-0.5] / [RICH_MISFIRE-lambda-max-1.19]
8 failed, 6 passed in 0.54s
```
(a), (d) and (f) pass on base as expected: (f) cannot match the base RICH box (λ max 1.0). (f) is red only for
R1 without the S2 filter; the `nofilter` mutant shows that.

## Implementation

- Ontology: the four R1 lines; `rich_co_min` 0.5; NEW `rich_lambda_ndir_max: 1.19`, `rich_ndir_hc_min: 1000`; the
  collision and masking `description:` text.
- `rule_engine.py`: masking co cap read from `faults.IGNITION_MISFIRE.signature.co.max` (R3); rich arm
  `(λ < rich_lambda_max or (λ < rich_lambda_ndir_max and hc > rich_ndir_hc_min)) and co > rich_co_min` (R2); in
  `_matching_fault_candidates`, RICH_MISFIRE is skipped when λ >= `rich_lambda_max` and hc <= `rich_ndir_hc_min`
  (S2, reaches `classify()` and `ranking.rank_candidates()`).
- Tests: NEW file (14 cases: a-d, f × 2 sensors; e × 4 edges); c1f moved to co 0.5 / hc 2500 (renamed `…_0_5_…`);
  the EGR_DILUTION/RICH pair now asserted `in` overlaps and uncovered; REASONING_RESOLVED + COOLANT/RICH and
  IGNITION/RICH; `gate_exposed_t_aud_934` + EGR_STUCK_OPEN/RICH (S1).
- After the code edits, before the R4 edits, the suite showed exactly the three planned failures
  (`3 failed, 515 passed`): test_egr_dilution_overlaps_are_reported, test_c1f…, test_collision_audit_no_unresolved_overlaps.

## Mutants (in memory: stdin driver, patched `rule_engine` source exec'd into `sys.modules`, no file write)

| mutant | red cases | expected |
|---|---|---|
| control (unpatched) | none, 14 passed | none |
| `nocap` (drop R3 cap) | b × 2 | b |
| `nohcgate` (drop the NDIR λ arm) | c × 2 | c |
| `allgate` (drop the HC condition of the NDIR arm) | d × 2, f × 2 | d |
| `nofilter` (drop S2) | f × 2 | f, both assertions |

`nofilter`, checked per assertion: `classify` → RICH_MISFIRE and `rank_candidates` holds RICH_MISFIRE, on both
sensors, so both (f) assertions fail. `allgate` also reddens (f): with no HC condition the rule arm emits RICH at
λ 1.005 before bound matching.

## VERIFICATION GATE

```
# 1.  14 passed in 0.41s                                   (base: no tests ran; n = 14)
# 2.  518 passed, 1 skipped, 4 deselected in 32.84s        (base 504; 504 + 14 = 518; no failed/error)
# 3.  9 lines: 44 (collision description), 53 rich_co_min, 54 rich_lambda_ndir_max, 55 rich_ndir_hc_min,
#     64 (masking description), 145 IGN co, 146 IGN co2, 169 RICH co, 173 RICH lambda
# 4.  after commit 176ab29e: only this note (committed in the last commit with the RESULT)
```
Task-end gate: syntax parse OK on 5 .py files; `py -m ruff check` all passed; `ruff --select S` on `rule_engine.py`
all passed (the tests carry only S101 `assert`, the pytest idiom of every file in the suite; `--ignore S101` all
passed); pyright 0 errors, 0 warnings; deployed-layout import `from wired import diagnose` OK; `isolation.py`
`violations: 1` (≤ 4; `labs\comlab\registry\tests\test_t_aud_775_d8.py:5`, not touched); `baseline.sh`: comlab
1293 passed/5 skipped, dnalab 27, dtclab 618, gaslab 518/1/4, obdlab 667, symptomlab 72, vinlab 448/8, apps/wired
322, apps/ui 169; its exit 1 comes from `isolation.py` (exit 1 alone, checked). Anti-orphan: both new keys are read
in `rule_engine.py:295, 497, 498`. Verdict: **CLEAN**.

## CODE REVIEW

- Scope: 6 paths, all in § Files to touch; no out-of-scope rule (cam order, `_candidate_rank`, EGR_STUCK_OPEN co max)
  touched. CLEAN.
- Contracts: no new payload field; two grammar keys, each read in code. CLEAN.
- Provenance: every new literal default carries `# wiki: GAS_WIKI §7.4/§7.6` or the existing GASWIKI-05 citation;
  YAML lines carry their source text and `; T-AUD-974`. CLEAN.
- Boundaries: no cross-lab import. CLEAN.
- Tests: no network; (e) uses the private `_signature_matches`, as `test_t_aud_971_rich_lean_widening.py` does.
- Craft: the masking cap reads the fault box through a `.get` chain (matches the file's style); `lchem` computed once
  in the rich arm.

## Remaining risks (redispatch)

- Face readings in the overlap (hc = 1000, o2 = 3.0 or nox = 50; masking is strict, the boxes are closed) are decided
  by the cam rule, the HC-gated arm or `_candidate_rank`, not by R3.
- On a no-cat car the collision entry gate (`co > 1.5`) still hides the rich arm for co 0.5-1.5 (unchanged rule).

## Time (redispatch)

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement + verify | 2026-12-16T09:27:18Z | 2026-12-16T09:34:24Z | 7 | ABSENT |
