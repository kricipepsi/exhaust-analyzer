# T-AUD-513 progress note: comlab EGR ΔNOx rule

## First action (baseline, read-only)

`cd C:/4DApp/repo && git branch --show-current && git rev-parse --short HEAD && grep -n '_DNOX_EGR_MIN' … && grep -n 'EGR stuck-closed' …`

- branch `audit-T-AUD-fixes-20261211` (ahead 7 of origin)
- `BASE = 40729230`
- `delta_engine.py:178` P0, verbatim; `delta_engine.py:524` `if d_nox is not None and d_nox >= DeltaEngine._DNOX_EGR_MIN:`
- `11_two_point_delta.md:88` P1, verbatim
- Preconditions: `checked`, no `MISSING`.
- `git status --short`: only T-AUD-506 files (`labs/gaslab/gaslab/data/gas_lab_ontology.yaml`, `labs/gaslab/gaslab/rule_engine.py`,
  `labs/gaslab/tests/unit/test_ontology.py`, `labs/gaslab/wiki/06b_…`, `?? apps/wired/audit_tasks/progress_notes/T-AUD-506.md`). I leave them alone.
- Verification steps 1, 2, 4, 5 baseline: NOT RUN yet. The task orders them after plan approval.

## Redispatch baseline (plan approved, correction 1)

- `git rev-parse --short HEAD` = `9e7eda33`. Since BASE `40729230`: `995d3844` (T-AUD-506, gaslab files only) and `9e7eda33` (task/plan files).
  `git show --stat` shows no comlab file in either one, so `BASE = 40729230` stays the resync base. P0 :178, branch :524, P1 :88 unchanged.
- Correction 1 has no `### Plan-time digest ###` table, so there is no digest to recompute.
- Verification baseline (2026-12-11T11:28Z):
  - 1: `1057 passed, 5 skipped` (= P2).
  - 2: `212 passed`.
  - 4: comlab, rest and vinlab `CLAIMS OK`; **gaslab `CLAIMS FAIL 43 error(s)`**, and all 43 are `drift … labs/gaslab/gaslab/rule_engine.py`. That
    file is T-AUD-506's (commit 995d3844), and its register is not re-keyed yet. It is pre-existing and not this row's.
  - 5: `CLAIMS OK comlab/wiki candidates 513 covered claims 595`.
  - 6: `OK facts: 2089 facts, 3815 claims; … CONFIRMED 303, CONTRADICTED 4, DESIGN_PARAMETER 714, OPEN 559, PARTLY 509`.

## Readiness challenge

- (a) Starting state matches: branch, P0, the `_match_gas_profile` branch at :524, and P1 at :88 are all as the task states (command above).
- (b) The rewritten `test_gas_egr_stuck_closed` will assert `gas_profile == "NONE"`. On base, the same readings give `EGR_STUCK_CLOSED`
  (measured below), so the test fails on `assert sig.gas.gas_profile == "NONE"` for the intended reason: the NOx branch still fires.
- (c) Independent derivation for the test readings (low hc=50 nox=1500 λ=1.006; frame hc=35 nox=2800 λ=1.002 o2=0.20):
  ΔHC = -15 (not ≥ +100, not ≤ -50), ΔNOx = +1300 (no branch after the fix), Δλ = -0.004 (not ≥ +0.05). The result is `NONE`.
  Trim is `ABSTAIN` (the frame is at the gas band), so `_assemble` gives primary `NONE`, family `None`, confidence `0.0`.
  Checked on base: `_match_gas_profile(-15, None, -0.004, 0.20)` → `NONE` (the d_nox=None path skips the EGR branch, which matches
  the post-fix code path). Full base signature: `EGR_STUCK_CLOSED -15 1300 -0.004 ABSTAIN EGR_STUCK_CLOSED lean_condition 0.92`.
- (d) No contradiction prevents implementation. There is one soft discrepancy (see Assumptions): CW0445 has no RULINGS row.
- (e) Teach-back: the delta engine stops reporting `EGR_STUCK_CLOSED` from a no-load idle→2500 rpm NOx rise. The P1 wiki line instead says that a loaded
  test is needed, and the CK0013/CW0445 register rows are retired. The decisive check is the rewritten `test_gas_egr_stuck_closed`: it is red on base and green after.
  Steps 4-6 also print `CLAIMS OK` ×4, `CLAIMS OK` and `OK facts`.

## Assumptions worked past

1. **CW0445 has no RULINGS row.** `grep -n 'CW0445' labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv` prints nothing (626 lines). Only CK0013
   is ruled there (line 604). R4 says "remove … its RULINGS row" for CW0445. With no row, there is nothing to remove. SOFT: the reviewer
   can confirm with the same grep. I will still retire CW0445 in `retired.csv` (reason cites the CK0013 ruling and T-AUD-490).
2. **`EGR_STUCK_CLOSED` has another producer, so the enums stay.** The GasLab ontology (`labs/gaslab/gaslab/data/gas_lab_ontology.yaml:465`,
   `gaslab/contracts.py:65`, `family_map.py:55`) emits it as a chemistry state, and `labs/comlab/registry/rules/lean_condition.json:164-177`
   consumes it. `vocabulary.py`, `schema_v2.py` and `test_t_coma_27_unrouted_states.py` are not touched.
3. **`GasProfileLit` member and the `_GAS_FAMILY` entry in `delta_engine.py`.** After the fix, `_match_gas_profile` no longer returns
   `"EGR_STUCK_CLOSED"`, so `GasProfileLit[3]` (:67) and `_GAS_FAMILY["EGR_STUCK_CLOSED"]` (:561) have no producer. I choose to **keep both**,
   because Out of scope names "`EGR_STUCK_CLOSED -> lean_condition` in the family map: not this row". The approved plan can override this
   (see Plan choice C2).
4. `labs/gaslab/audit_tasks/wikiaudit/research_prompts/slices.csv:570` holds `T-AUD-269,CK0013`. It is a historical slice record, it is not in
   Files to touch, and I leave it. If step 6 flags it, that is a hand-back.

5. **HEAD moved since the plan stop** (`40729230` → `9e7eda33`): T-AUD-506 commit `995d3844` (gaslab only) and the plan-approval commit.
   No comlab file changed, so `BASE = 40729230` stays the resync base.
6. **C0659 backs three claims, not only CW0445** (`grep -n C0659 apps/wired/audit_tasks/labaudit/comlab_wiki_claims.csv` → CW0445, CW0446 (NOx 1500),
   CW0447 (NOx 2800, same_as W0738)). R4 removes C0659, and the new P1 line has no number. So I retired CW0446 and CW0447 too, in the same way as CW0445
   (none of the three has a RULINGS row). SOFT, finding 2 in `T-AUD-513.blocker.json`.
7. **`crosscheck_comlab.csv` did not round-trip**, so the comlab-code dry run printed `REFUSE crosscheck_comlab.csv`. Only line 193 (CK0365, T-AUD-437)
   quotes a cell that csv does not quote. The C2 csv rewrite (CK0013 removed) made the file canonical: one quote pair went, and no parsed
   value changed. Then the resync ran. SOFT, finding 1 in `T-AUD-513.blocker.json`. `retired.csv` does not round-trip (13 lines), so I appended to it
   and did not rewrite it.
8. **The `d_nox` parameter of `_match_gas_profile` is now unread.** I keep it, per the approved plan (it deletes only the constant and the branch),
   so the call site and the `GasDelta.d_nox` field stay. ruff and pyright do not flag it.

## Plan

### Approach: option (a), chosen

- `delta_engine.py`: delete the P0 line (:178) and the two-line branch at :524-525. Update the `_match_gas_profile` docstring/order
  comment only if it names EGR (it does not today, so no change).
- `test_delta_engine.py::test_gas_egr_stuck_closed`: keep the name and the readings. Rewrite the docstring to cite R1 (no-load NOx cannot
  show an EGR fault; a loaded test is needed). Assert `sig.gas.gas_profile == "NONE"`, `sig.gas.d_nox == 1300` (the delta is still
  computed and carried), `sig.primary_profile == "NONE"`, `sig.target_fault_family is None`.
- `11_two_point_delta.md:88` becomes:
  `| EGR stuck-closed | not diagnosed: a no-load delta cannot see an EGR fault; a loaded test is needed | delta-relations/07 |`
  This line has no digits. Step 3 greps for `EGR stuck-closed` and must find this line with no `ΔNOx ≥`.
  Note: `delta-relations/07` is a chunk id, not a threshold. I keep it as the source pointer, and it holds a digit. If Cowork reads "free of numbers"
  as covering the chunk id, the alternative is `| EGR stuck-closed | not diagnosed: … | R1 (T-AUD-513) |`. **Cowork: choose one (C3).**

### Option rejected: (b)

There is no load signal in `DeltaEngine`. `SecondOperatingPointFrame` carries `rpm_state_bucket`, `engine_rpm`, the gas channels, λ and the architecture fields
(`_gas_frame` in the test builds it with exactly these). There is no load, MAP-under-load or ASM field, so a gated EGR rule would have no input. The tradeoff that
lost: (a) drops a diagnosis entirely until a loaded-test feature exists. (b) would keep it, but it needs a new schema field with no producer (rule 4).

### Choices left open

- C1 Test: rewrite in place (taken) vs a new test (rejected, because R2(a) says rewrite, do not delete).
- C2 `GasProfileLit` / `_GAS_FAMILY` EGR entries: keep (taken, per Out of scope) vs remove (rejected; it would widen the diff into the family map
  that the task places out of scope). Keeping them leaves two dead entries; ruff/pyright do not flag them.
- C3 Wiki source cell: keep `delta-relations/07` (taken) vs replace it with the ruling id.
- C4 Retire CW0445 (taken, because P1 keeps no threshold number) vs keep it (rejected).

### Commands and the paths they write

1. Baseline (after approval): Verification steps 1, 2, 4, 5 → no writes except `case_library.html`, which is restored by step 1's checkout.
2. Red gate: edit the test only, then run `cd labs/comlab && PYTHONDONTWRITEBYTECODE=1 $PY -m pytest -p no:cacheprovider -q tests/unit/test_delta_engine.py -k egr`
   → expect 1 failed on the `gas_profile == "NONE"` line. Record it.
3. Edit `delta_engine.py` and the wiki line; re-run step 2 (pass), then Verification 1-2, py_compile, `py -m ruff check`, `ruff --select S`, and pyright on the two .py files.
4. Commit 1: `git add` the 3 paths, then commit `fix(T-AUD-513): drop no-load ΔNOx EGR diagnosis`.
5. Register (R4), from `apps/wired/audit_tasks/codeaudit`:
   `$PY -I resync_register.py --register comlab-code --base 40729230` and `--register comlab-wiki` (dry). Gate G1: every CHANGED/GONE
   line is in `delta_engine.py` or is `11_two_point_delta.md:88`. Expected: K0013 GONE. Lines after :178 in `delta_engine.py` shift by -1 and after
   :524 by -3, so they are CHANGED (line-only), and C0659 is CHANGED.
   Then `--apply`, then `--drop-gone` for the code register. Writes: `candidates_comlab.csv`, `claims_comlab.csv`, `comlab_wiki_candidates.csv`,
   `comlab_wiki_claims.csv` (all via the tool).
6. A Python `csv` script (newline='' and LF kept, UTF-8) does these edits:
   - removes CK0013 from `crosscheck_comlab.csv` and from `RULINGS.csv`;
   - removes C0659 from `comlab_wiki_candidates.csv` and CW0445 from `comlab_wiki_claims.csv`, if the resync left them;
   - appends to `retired.csv`: `CK0013,T-AUD-513,<content of the RULINGS row and the claim>` and `CW0445,T-AUD-513,<claim content; P1 now states no threshold>`.
7. `cd labs/gaslab/audit_tasks/wikiaudit && $PY -I facts/facts.py build`. Writes `FACTS.csv` and `FACT_MEMBERS.csv` (F0012 loses both
   members). I record each status count that changed.
8. Verification 4, 5, 6. Commit 2 lists the 9 register/facts paths explicitly. It never stages T-AUD-506 files.
9. Note + RESULT, commit 3.

### Gates this plan adds

- **G1 (resync diff scope)** checked on: nothing yet (dry-run output after commit 1). It runs over: the CHANGED/GONE lines printed by both dry runs
  (step 5). False pass: a line moved in `delta_engine.py` whose text also changed for an unrelated reason would be accepted as in-scope. I mitigate this by
  comparing each CHANGED text against `git diff 40729230 -- delta_engine.py`. False fail: none expected; a T-AUD-506 file is not in the comlab registers.
- **Red gate (step 2)** checked on: the base readings (measured above → `EGR_STUCK_CLOSED`). It runs over: one test. False pass: if `_request`'s
  defaults changed the trim to a family, the assertion on `target_fault_family` would catch it. False fail: none.
- **Order dependence:** step 5 runs against commit 1 (the resync reads HEAD vs BASE), so commit 1 must precede it. Step 7 reads every register
  on disk, including uncommitted T-AUD-506 edits (R5: accepted).

## Implementation (redispatch)

- Red gate: `pytest -q tests/unit/test_delta_engine.py -k egr` on base code → `1 failed`:
  `>       assert sig.gas.gas_profile == "NONE"` / `E       AssertionError: assert 'EGR_STUCK_CLOSED' == 'NONE'`. After the code edit: `28 passed`.
- Commit 1 `4ae9d1cb`: delta_engine.py (P0 line and the 2-line branch deleted), test rewrite, P1 wiki line.
- G1 dry runs (after commit 1 and the C2 removals): comlab-code `moved 13 changed 0 gone 1` (GONE K0013 delta_engine.py:178); all 27 changed
  candidate diff lines are in `delta_engine.py`. comlab-wiki `moved 0 changed 0 gone 0`, because C0659 had already been removed under C2.
  (The first wiki dry run, before C2, showed `CHANGED C0659 wiki/11_two_point_delta.md:88->88`, the P1 line only.)
- C2 before apply: 4 lines appended to `retired.csv` (CK0013 with its claim, RULINGS and crosscheck rows; CW0445 with claim and candidate; CW0446;
  CW0447). Removed CK0013 from `crosscheck_comlab.csv` and `RULINGS.csv`, CW0445-0447 from `comlab_wiki_claims.csv`, and C0659 from `comlab_wiki_candidates.csv`.
- C1: `resync_register.py --register comlab-code --base 40729230 --apply --drop-gone` → `DROPPED candidates K0013 claims CK0013`,
  `moved 13 … crosscheck rows 9`. The wiki `--apply` printed no change.
- `facts.py build`: facts 2089 → 2087, claims 3815 → 3811, domain code claims 924 → 923, CONTRADICTED 4 → 3, OPEN 559 → 558; the rest are unchanged.
  This matches my derivation: F0012 (CK0013+CW0445, CONTRADICTED) and F0618 (CW0446 alone, OPEN) go, and W0738 keeps its own fact.
- Commit 2 `6ef21c8d`: 9 register/facts paths.

## VERIFICATION GATE

Run 2026-12-11T11:32:49Z on `6ef21c8d`:
1. `1057 passed, 5 skipped` (base: the same, = P2); case_library.html restored.
2. `212 passed` (base: the same).
3. No `_DNOX_EGR_MIN` line; `88:| EGR stuck-closed | not diagnosed: a no-load delta cannot see an EGR fault; a loaded test is needed | delta-relations/07 |`.
4. `CLAIMS OK` ×4: comlab 745/795, gaslab 188/191, rest 406/447, vinlab 135/135. (Base gaslab `CLAIMS FAIL 43` was T-AUD-506 drift in rule_engine.py, cleared by its commit `8e5ca045`.)
5. `CLAIMS OK comlab/wiki candidates 512 covered claims 592` (base 513/595).
6. `OK facts: 2087 facts, 3811 claims; … CONTRADICTED 3 … OPEN 558 …`.
7. Only untracked progress notes: T-AUD-506 (`.md`, `.blocker.json`, not mine) and this row's note and blocker record (in commit 3).
- Task-end gate: py_compile OK; `ruff check` All checks passed; `ruff --select S`: 82 S101 (test asserts; base 81, +1 = the new assert);
  pyright: 17 errors, the same set on base (diffed, `reportOptionalMemberAccess`/`reportCallIssue` in the test file; none new); import sanity `import ok`;
  `isolation.py` `violations: 4`.
- Verdict: **CLEAN**.

## CODE REVIEW

- Scope: every changed line is in Files to touch. The out-of-scope list holds: no other delta profile or constant changed, and vocabulary.py,
  schema_v2.py, LC-004 and the `_GAS_FAMILY` map are untouched (GasLab still produces `EGR_STUCK_CLOSED`, assumption 2).
- Provenance: no new numeric literal. The wiki line holds no number other than the chunk id `delta-relations/07` (C3).
- Anti-orphan: nothing new defined. The left-over items are `GasProfileLit` "EGR_STUCK_CLOSED" (:67), `_GAS_FAMILY` (:558) and the unread `d_nox`
  parameter (assumption 8). They are dead in this module but legal, and the approved plan keeps them (C2).
- Test: not deleted. It asserts the profile `NONE`, `d_nox == 1300`, primary `NONE` and family `None`; the readings are unchanged.
- No finding is blocking.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → plan stop | 2026-12-11T11:24:56Z | 2026-12-11T11:26:31Z | 1 | ABSENT |
| redispatch → finish | 2026-12-11T11:27:55Z | 2026-12-11T11:33:45Z | 5 | ABSENT |
| total | | | 6 (expected 35, stop rule 60) | ABSENT |
