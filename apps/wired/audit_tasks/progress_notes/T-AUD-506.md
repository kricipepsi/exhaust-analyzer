# T-AUD-506 progress note — GASLab EGR_DILUTION_MISFIRE CO band

Task: `repo/apps/wired/audit_tasks/T-AUD-506_gaslab_egr_dilution_co_506(3).md` · plan: APPROVED on redispatch
(correction 1, C1-C5). The first session stopped at the plan gate. The plan below is the approved plan.

## Baseline (First action and Preconditions)

- `git status --porcelain`: no line. Branch `audit-T-AUD-fixes-20261211`. `BASE` = `3cabf3dc`.
- `sed -n '536p'` of the ontology prints P0 exactly.
- `grep -n` of the 06b wiki prints `92:- **gas_vector:** HC moderate–high | CO low–moderate | CO₂ low | O₂ moderate–high | NOₓ low | λ variable` (P4, line 92).
- Preconditions loop: `checked`, no `MISSING` line.
- Steps 1-3, 6, 7 and the base v7 run (`BASE_RUN`) are NOT RUN yet: the task orders them after plan approval.

## Readiness challenge

- (a) Starting state matches the task: clean tree, branch `audit-T-AUD-fixes-20261211`, HEAD `3cabf3dc`, P0 on line
  536, P4 on line 92 (First action command above).
- (b) The NEW test `test_t_aud_506_egr_dilution_co` is not written yet (no edit before approval). On the base it must fail
  on `assert signature["co"] == {"min": 0.0, "max": 0.5}` with left side `{'min': 1.5, 'max': 15.0}` (the P0 value).
  It is run red on redispatch before the ontology edit.
- (c) Independent derivation (in-memory, no write, `load_ontology()` + deep copy with R1 `co` applied):
  `find_uncovered_overlaps` EGR pairs go from {INCOMPLETE_COMBUSTION, RICH_MISFIRE} (base) to {CAM_TIMING_ADVANCED,
  COOLANT_LEAK_INTERNAL, IGNITION_MISFIRE, INCOMPLETE_COMBUSTION} (R1). The turbo-seal reading (HC 720, CO 0.07) gives
  base forced → POA_SIGNATURE, NA → VVT_FAILURE; R1 → EGR_DILUTION_MISFIRE for both; R1 + EGR skipped (option a) →
  POA_SIGNATURE / VVT_FAILURE again. This agrees with P3 (3 failures) and with the three named tests.
- (d) No contradiction blocks the work. R2 is a required design choice; the plan below makes it.
- (e) Teach-back: the EGR_DILUTION_MISFIRE CO box becomes 0.0–0.5 % (wiki says "CO low–normal"), and the rule engine
  stops matching a fault whose gate (`requires_dtc`) gaslab cannot satisfy, so the new low-CO box takes no
  ignition-misfire or POA reading. The decisive checks are the NEW pin test (red on base, green after) and the three P3
  tests passing with no deletion or skip of them, then steps 1-8.

### Assumptions worked past

- A1. `requires_dtc` faults population = {EGR_DILUTION_MISFIRE} only
  (`python -c "...[n for n,e in o['faults'].items() if e.get('requires_dtc')]"` → `['EGR_DILUTION_MISFIRE']`). The skip
  keys on the field, not the name, so it covers only that fault today.
- A2. No other path emits EGR_DILUTION_MISFIRE: the only `routes_to` in the ontology is `WORN_PISTON_RINGS` (line 407),
  and `grep -rn EGR_DILUTION labs/gaslab/gaslab` finds only the enum, the family map, the ontology and
  `resolution._MISFIRE_FAMILY_SIGNATURES`.
- A3. The wiki already names option (a)'s consumer: 06b line 195, "Consumer: `rule_engine._matching_fault_candidates`
  (requires_dtc)". Line 91 ("`resolution.py` does not consume `requires_dtc` in v1") stays true. So R2 needs no wiki
  edit beyond R1.

## Plan

### R2 choice: option (a), skip `requires_dtc` faults in bound matching

Rejected: option (b), a `dna` edge or `dna_gate` `egr_equipped == true` on EGR_DILUTION_MISFIRE (consumers:
`resolution.apply_differentiators`, the `dna` edge and `dna_gate` branches; `audits._has_resolution` counts both).
Why it lost:
- `egr_equipped` says that the car has EGR, not that the EGR valve is stuck open. Most current petrol cars have EGR. So
  every low-CO, high-HC idle reading on such a car (ignition misfire, POA) still goes to EGR_DILUTION_MISFIRE. That is
  the catch-all that the Goal and Context forbid ("no healthy-CO high-HC reading ... without the evidence its gate asks
  for"). The gate asks for a DTC, not for the DNA flag.
- A `dna_gate` raises the ontology DNA-gate count from 6 to 7. That trips the else branch of the gate-count test in
  `test_validators.py` (line ~416 asserts `== 6`), which is a second test change.
- It hides the collision from the audit (the pairs become "covered") while the classifier still collides on EGR cars:
  a false pass of the collision audit.
Cost of (a), accepted: EGR_DILUTION_MISFIRE becomes unreachable from gaslab v1 until a DTC input exists. This matches
`tests/fixtures/descriptor.py` line 198 ("unreachable in v1 — requires DTC evidence; audit AF-2") and wiki 06b line 195.
v7 corpus: no case file under `apps/wired/v7` names EGR_DILUTION_MISFIRE (`grep -rl` outside `runs/` finds none), so a
moved case can only be one that the base classified as EGR_DILUTION_MISFIRE by bounds; step 5 reports it.

### Edits (commit 1)

1. `labs/gaslab/tests/unit/test_ontology.py`: add `test_t_aud_506_egr_dilution_co` after `test_t_aud_358_normal_nox`,
   same form: load the signature of EGR_DILUTION_MISFIRE and `assert signature["co"] == {"min": 0.0, "max": 0.5}`
   (comment W1671). Run it alone first on the base: expect 1 failed, with the line above. Record the failing line.
2. `labs/gaslab/gaslab/data/gas_lab_ontology.yaml` line 536 → R1 text exactly:
   `      co:  { min: 0.0, max: 0.5 }    # T-AUD-506: EGR dilution = high HC, low or normal CO (W1671)`. No other line.
3. `labs/gaslab/wiki/06b_fault_atlas_valvetrain_egr_combustion.md` line 92: `CO low–moderate` → `CO low–normal`. No other
   change.
4. `labs/gaslab/gaslab/rule_engine.py`, `_matching_fault_candidates`, after the `SAMPLE_INVALID`/`COOLANT_LEAK_INTERNAL`
   skip (line 214-215), insert:
   ```python
           if entry.get("requires_dtc"):
               continue  # T-AUD-506: DTC-gated (EGR_DILUTION_MISFIRE); gaslab v1 has no DTC input — wiki: GASWIKI-06B §FAULT_EGR_DILUTION_MISFIRE
   ```
   Signature unchanged: `(reading, engine_state, ontology, dna=None) -> list[str]`, raises nothing new. Boundary: key
   absent or `false` → matched as before; `true` → skipped.
5. `labs/gaslab/tests/unit/test_rule_engine_reachability.py`: `DEFERRED_UNREACHABLE = {"EGR_DILUTION_MISFIRE"}` with a
   comment (requires_dtc; gaslab v1 has no DTC input; T-AUD-506). Effect: `test_t_p8_6_target_reachable[EGR_DILUTION_MISFIRE]`
   skips (step 1 skipped count 2 → 3), and the full-enum test subtracts it. Not a deleted test: the skip path is the
   test's own documented mechanism.
6. `labs/gaslab/tests/unit/test_audits_filtering_edges.py::test_egr_dilution_overlaps_are_reported`, updated to the new
   truth (kept, not deleted): assert the RICH_MISFIRE pair is in neither `find_overlaps` nor
   `find_uncovered_overlaps` (CO boxes 0.0–0.5 vs RICH ≥ its min are disjoint); assert the INCOMPLETE_COMBUSTION and
   IGNITION_MISFIRE pairs are still reported as uncovered (the audit still sees the overlap; the gate lives in the rule
   engine). Docstring names T-AUD-506.
7. `labs/gaslab/tests/unit/test_validators.py::test_collision_audit_no_unresolved_overlaps`: replace the hard-coded
   `KNOWN_UNRESOLVED_V1` pair set with a rule computed from the ontology: skip a pair when either fault has
   `requires_dtc: true`, with a comment that `rule_engine._matching_fault_candidates` never matches such a fault, so
   the pair cannot collide at classification (T-AUD-506). Also update the stale comment at line 173-175.
   - Population checked on: R1 ontology, in memory: uncovered pairs with a `requires_dtc` member = the 4 EGR pairs above.
     Population it runs over: every pair from `find_uncovered_overlaps(load_ontology())` (step 1, `pytest -q`).
   - False pass: a future `requires_dtc` fault that some other rule (not bound matching) emits would be exempt while it
     can collide. Today none exists (A2). False fail: none; a pair without the field is judged exactly as before.
   - Order: this rule depends on edit 4 (the skip). Both land in commit 1; step 1 runs after both.
   Rejected for 7: adding the two new pairs to a hard-coded set (passes, but drifts silently if the box moves again).
8. `test_rule_engine.py`: no edit. `test_turbo_seal_submode_gated_on_forced` passes by edit 4 (simulated above).
   No other fault box moves (R2, Out of scope).

Inner loop per `.py` edit: `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, pyright on
`rule_engine.py` and the four test files.

### Commands, in order, and the paths they write

1. Base runs (after approval, before edits): Verification steps 1, 2 (then `git checkout -- labs/comlab/registry/docs/case_library.html`), 3, 6, 7; then the
   First action v7 command → writes a new folder under `apps/wired/v7/runs/` (check whether it is tracked or ignored;
   record it), and `BASE_RUN: <folder>` into this note.
2. Red run: `cd labs/gaslab && PYTHONDONTWRITEBYTECODE=1 $PY -m pytest -p no:cacheprovider -q tests/unit/test_ontology.py -k t_aud_506`.
3. Edits 2-7, then step 1 (expect `passed`, `3 skipped`, no `failed`), steps 2, 3.
4. `git add` the 7 paths (ontology, rule_engine, wiki 06b, four tests) by name; commit 1
   `fix(T-AUD-506): EGR_DILUTION_MISFIRE CO 0.0-0.5, requires_dtc skipped in bound matching, pin test`.
5. R5 dry runs: `resync_register.py --register wiki --base 3cabf3dc` (expect CHANGED for ontology 536 and wiki 92
   only; any other CHANGED or any GONE → hard stop per R6) and `--register gaslab-code --base 3cabf3dc` (expect moved
   lines only for `rule_engine.py` below line 215; report its lines). Then both with `--apply` → write
   `labs/gaslab/audit_tasks/wikiaudit/{candidates,claims}.csv` and `apps/wired/audit_tasks/codeaudit/{candidates,claims}_gaslab.csv`.
6. Set W1671 `value` to `0.0 – 0.5` in `labs/gaslab/audit_tasks/wikiaudit/claims.csv` with Python `csv`, line ending
   kept (detect `\r\n` vs `\n` first, pass `lineterminator`; verify `git diff --stat` shows one line).
7. `facts/facts.py build` → writes `FACTS.csv`, `FACT_MEMBERS.csv`; record each changed status count.
8. Commit 2 (register paths by name). Steps 4-8 of Verification. RESULT, `## Time`, VERIFICATION GATE and CODE REVIEW
   blocks; commit 3 (note and RESULT).

### R6 checks

Hand back hard if the wiki dry run prints any CHANGED line beyond ontology 536 and wiki 92, or any GONE line, or if
`git diff 3cabf3dc -- labs/gaslab/gaslab/data` shows a line outside EGR_DILUTION_MISFIRE.

## Redispatch (plan APPROVED)

BASE_RUN: 20261211_122406

### Baseline on redispatch (before the first edit)

- First action:
  - The porcelain shows only this note (untracked).
  - Branch `audit-T-AUD-fixes-20261211`. HEAD `9687451d` (Cowork plan-approval commits on top of `3cabf3dc`).
  - `git diff --stat 3cabf3dc HEAD` touches no `labs/gaslab/gaslab` file and no `labs/gaslab/wiki` file.
  - P0 is on line 536, and P4 is on line 92.
  - Correction 1 has no `Plan-time digest` table, so there is no digest to recompute.
  - `BASE` stays `3cabf3dc` (C5).
- Step 1: `286 passed, 2 skipped, 4 deselected` (= P1). Step 2: `1057 passed, 5 skipped` (= P2). Step 3: `212 passed`.
- Step 6: `CLAIMS OK` comlab 746/796, gaslab 188/191, rest 406/447, vinlab 135/135.
- Step 7: `OK facts: 2089 facts, 3815 claims; ... CONFIRMED 303, CONTRADICTED 4, DESIGN_PARAMETER 714, OPEN 559, PARTLY 509`.
- Base v7 run `20261211_122406` (`apps/wired/v7/runs/` is git-ignored, `.gitignore:58`). Per-dimension counts:
  fault_family 85, fault_code 149, state 7, confidence 112, perception_gap 75, demotion_note_contains 5.
- Red run (R3), the NEW test alone on the base ontology: `1 failed, 14 deselected`. Failing line:
  `assert signature["co"] == {"min": 0.0, "max": 0.5}`, with
  `AssertionError: assert {'min': 1.5, 'max': 15.0} == {'min': 0.0, 'max': 0.5}`.

### Implementation

- Commit 1 `995d3844`: plan edits 1-7, plus one hunk that the plan does not name (S1).
- Edit 6 / C1: `find_overlaps` is in `gaslab.resolution`, not in `gaslab.audits`
  (`grep -rn "def find_overlaps" labs/gaslab` gives `gaslab/resolution.py:201`). The import comes from there.
- S1 (SOFT, test change outside the plan): after edits 2-7, step 1 printed
  `FAILED tests/unit/test_validators.py::test_chemical_signature_30_values_emit` and `1 failed, 285 passed, 3 skipped`:
  `Only 34/35 ChemicalSignature values seen. Missing (1): ['EGR_DILUTION_MISFIRE']`.
  - Frame: the `assert len(seen) == 35` line in `test_validators.py` raised `AssertionError`.
  - Invariant: every ChemicalSignature value is emitted.
  - Hypothesis: option (a) makes the fault unreachable, which is the plan's accepted cost. P3 measured R1 alone, so it
    could not show this failure.
  - Patch: assert `missing == {faults with requires_dtc}`, keyed on the field as C2 orders. The test is not weaker:
    the 34 other values must still appear, and the gated fault must now be absent.
- Commit 2 `8e5ca045`: the register resync, the W1671 value and the facts rebuild.
- Parallel rows on the branch: Cowork commit `9e7eda33`, and T-AUD-513 implementer commit `4ae9d1cb` (comlab
  `delta_engine.py`). They landed between and after my commits. I did not touch their files.

### R5 register

- Wiki dry run: `CHANGED C1535 gaslab/data/gas_lab_ontology.yaml:536->536 ...`, then
  `RESYNC wiki base=3cabf3dc moved 0 changed 1 gone 0 claims re-keyed 1 crosscheck rows 0`.
  - There is no CHANGED line for wiki line 92, because that line is not a candidate. In 06b, only line 91 is a
    candidate (`C0535`).
  - So the output has fewer lines than R5 expects, and no unexplained line. This is not an R6 stop (S3).
- gaslab-code dry run: `RESYNC gaslab-code base=3cabf3dc moved 43 changed 0 gone 0 claims re-keyed 44 crosscheck rows 44`.
  It has no CHANGED line and no GONE line, so this is not a C5 stop.
- Apply: the same lines without `(dry run)`. Field check against HEAD with Python `csv`:
  - `candidates_gaslab.csv`: 43 rows, `line` only.
  - `claims_gaslab.csv`: 44 rows, `line` only.
  - `crosscheck_gaslab.csv`: 44 rows, `line` only.
  - All three files: every changed row is in `labs/gaslab/gaslab/rule_engine.py`.
  - `wikiaudit/candidates.csv`: 1 row (C1535), `sha` and `text`.
- S2 (SOFT, scope): the apply also writes `crosscheck_gaslab.csv`, which is not in `### Files to touch ###`. I committed
  it in commit 2. Precedent: `39d72a5e` and `51cfcf2b`.
- W1671 (C4):
  - `claims.csv` uses LF line endings (0 CR) and round-trips through `csv` byte for byte.
  - It has exactly one W1671 row.
  - Field diff: `[(1670, 5, '1.5 – 15.0', '0.0 – 0.5')]`, so `value` is the only field that changed.
  - `git diff --stat` shows 1 line.
- `facts.py build` wrote FACTS.csv and FACT_MEMBERS.csv byte-identical (no git diff). No status count changed:
  CONFIRMED 303, CONTRADICTED 4, DESIGN_PARAMETER 714, OPEN 559, PARTLY 509.
- S4: W1671 is in fact F2065, not in F2072 (F2072 now holds W1678). F2065 stays `CONTRADICTED` until Cowork re-rules
  W1671 in RULINGS.csv.

### Assumptions worked past (redispatch)

- A4. S1-S4 are soft. They are in `T-AUD-506.blocker.json` (validator `OK`).
- A5. Step 6 for comlab at HEAD prints `CLAIMS FAIL 14 error(s)`, and all 14 errors are
  `ERROR drift ... labs/comlab/comlab/analytics/delta_engine.py`.
  - The cause is T-AUD-513 commit `4ae9d1cb`, which still owes its register resync. I did not touch that file.
  - On an export of my commit `8e5ca045` (`git archive 8e5ca045 apps labs` into
    `C:/4DApp/recheck/T-AUD-506_at_8e5ca045`), all four groups print `CLAIMS OK`, with the baseline counts.

## VERIFICATION GATE

| step | result |
|---|---|
| 1 | `286 passed, 3 skipped, 4 deselected`, no failure. +1 NEW test; EGR reachability is now skipped (2 skips → 3) |
| 2 | `1057 passed, 5 skipped` |
| 3 | `212 passed` |
| 4 | fault_family 85, fault_code 149, state 7, confidence 112, perception_gap 75, demotion_note_contains 5. Identical to the base |
| 5 | no moved case; `compared 314` (base `20261211_122406` vs `20261211_122740` and vs `20261211_123039`). Neither results.json contains `EGR_DILUTION` |
| 6 | final run at HEAD `6ef21c8d` (after T-AUD-513 committed its resync): four `CLAIMS OK` (comlab 745/795, gaslab 188/191, rest 406/447, vinlab 135/135). The earlier comlab FAIL is explained in A5 |
| 7 | at `6ef21c8d`: `OK facts: 2087 facts, 3811 claims; ... CONFIRMED 303, CONTRADICTED 3, DESIGN_PARAMETER 714, OPEN 558, PARTLY 509`. CONTRADICTED 4→3 and OPEN 559→558 come from T-AUD-513 (`6ef21c8d` message), not from this row. W1671 is now in F2063, still `CONTRADICTED` |
| 8 | `?? .../T-AUD-506.md` and `?? .../T-AUD-506.blocker.json` (this row; both go in commit 3); `?? .../T-AUD-513.md` and `?? .../T-AUD-513.blocker.json` (parallel row, left alone) |

Gaslab data diff: `git diff 3cabf3dc -- labs/gaslab/gaslab/data` changes only line 536 (EGR_DILUTION_MISFIRE `co`).

## CODE REVIEW

- `py_compile`: OK on the 5 `.py` files.
- `ruff check`: `All checks passed!`.
- `ruff --select S`: `rule_engine.py` is clean. The test files have 71 S101 (`assert` in pytest, the existing convention).
- pyright 1.1.410: `0 errors, 0 warnings`.
- Import sanity: `import ok`.
- `isolation.py`: `violations: 4` (unchanged).
- Anti-orphan: `rule_engine.py:216` reads `requires_dtc`. The ontology defines it.
- `baseline.sh`: NOT RUN. The task's Verification does not ask for it, and steps 1-3 cover the touched suites.
- Scope: each changed line traces to R1, R2 (a), R3 or R5, except S1 and S2 (both recorded). The 06b lines 149 and
  172, `descriptor.py` and the other fault boxes are unchanged.
- Provenance: the new `continue` carries a `wiki:` citation, and the ontology line cites W1671.
- Verdict: CLEAN-WITH-FINDINGS. The comlab claims drift at HEAD comes from the parallel row (A5). S1 and S2 need
  Cowork's ruling.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + plan | 2026-12-11T11:17:59Z | 2026-12-11T11:20:40Z | 2 | ABSENT |
| redispatch: baseline, implement, register, verify | 2026-12-11T11:23:07Z | 2026-12-11T11:33:34Z | 10 | ABSENT |
| RESULT and commit 3 | 2026-12-11T11:33:34Z | 2026-12-11T11:34:34Z | 1 | ABSENT |
