# T-AUD-370 progress note

BASE_RUN: 20261210_092123

## Baseline (First action, 2026-12-10T08:20:30Z)

- `git status --porcelain`: no line. Branch `audit-T-AUD-370`. `BASE` = `7fcfa36c`.
- `grep -c UNCLASSIFIED`: `contracts.py:0`, `vocabulary.py:0`, `schema_v2.py:0`.
- Preconditions: `checked`, no `MISSING` line.
- Step 1 (gaslab): `281 passed, 2 skipped, 4 deselected` (= P1).
- Step 2 (comlab registry tests): `1001 passed, 5 skipped` (= P2); `case_library.html` restored.
- Step 3 (apps/wired): `200 passed` (= P3).
- Step 6: `CLAIMS OK` for comlab (753/807), gaslab (188/191), rest (406/447), vinlab (122/122).
- Step 7: `OK facts: 2087 facts, 3803 claims; ...`.
- v7 base run `20261210_092123`: fault_family 94, fault_code 175, state 10, confidence 131, perception_gap 75,
  demotion_note_contains 5.

## Readiness

- (a) Starting state matches the task: clean tree, branch `audit-T-AUD-370`, three `:0` lines, P1-P3 reproduced.
- (b) The three NEW tests fail on the base for the intended reason: `"UNCLASSIFIED"` is not a member of
  `ChemicalSignature` / `ChemistryState`, and `SIGNATURE_TO_FAMILY[UNCLASSIFIED]` cannot be named (AttributeError).
- (c) Decisive value derived from the code: on the base `_build_observation` already gives `None` for the string
  (`ChemistryState(...)` raises `ValueError`, caught at `integration_shim.py:558`), so the shim test's red line on the
  base is `ChemistryState("UNCLASSIFIED")`. After R1 without R3 the observation would hold
  `ChemistryState.UNCLASSIFIED`, so the mutant fails on `chemistry_state is None`. Enum count 34 -> 35.
- (d) No contradiction: every write is in `### Files to touch ###`; R1-R6 decide each choice.
- (e) Teach-back: add `UNCLASSIFIED` as the 35th member of the three chemical-state enums and the two vocabulary
  sections, with no family and no COMLab chemistry evidence. The decisive check is the three NEW tests red-then-green,
  the shim mutant red, and the v7 corpus unchanged (step 5 prints only `compared 314`).

## Assumptions worked past

- none.

## Blocked

Hand-back stop (c), HARD. Record: `progress_notes/T-AUD-370.blocker.json` (validator `OK`).

1. SCOPE: `impl_guard` refuses 6 of the 13 R1-R4 files that `### Files to touch ###` names. The bullets at task lines
   138 and 140-141 wrap, and `impl_guard.py:116` (`if not WRITE_TAG_RE.search(line): continue`) keeps only lines that
   carry a `MODIFY` tag. Refused: `labs/comlab/comlab/schemas/vocabulary.py`, `labs/comlab/registry/schema_v2.py`,
   `labs/gaslab/tests/unit/test_contracts.py`, `labs/gaslab/tests/unit/test_family_map.py`,
   `labs/comlab/registry/tests/test_integration_shim.py`, `labs/comlab/tests/e2e/test_chemical_signature_surface.py`.
   Settling command: the `parse_allow_list` one-liner in the blocker record; its output lists 9 ALLOW paths, none of
   the six.
   Hard, because a partial R1 (GASLab enum only) breaks the parity tests and leaves half a contract change on the branch.
   Writing the six files through Bash would get around a control.
   Fix (Cowork): put each wrapped bullet on one line, or put a write tag on every continuation line, then relaunch.

Edits made and undone: before the guard refused the first `Edit`, I appended the three NEW tests through Bash heredocs to
`test_family_map.py`, `test_contracts.py` and `test_integration_shim.py`. I undid them with `git restore`.
`git status --porcelain` now shows only this note and its `.blocker.json`.

Other precheck results (all as expected): the step 5 script on base vs base prints `compared 314` and no case line.
`resync_register.py --help` lists 19 registers.

## Redispatch (2026-12-10T08:25:14Z)

- Cowork corrected the task in `77a18ba0` ("Files to touch one path per line (B27)"). `git diff --stat 7fcfa36c 77a18ba0`
  touches only the task file and `authoring/T-AUD-370.author.md`. `impl_guard.parse_allow_list` now lists 29 paths.
- First action again: branch `audit-T-AUD-370`; HEAD `77a18ba0`, recorded as `BASE` for R6, criterion 2 and the
  RESULT log; three `:0` lines.
- Assumption worked past: `git status --porcelain` is not empty. It shows the three hand-back files of round 1 (this
  note, `T-AUD-370.blocker.json`, the round-1 RESULT). They are mine, so I keep them. The note and RESULT are updated
  in place, and the blocker record is committed in commit 3 as round-1 evidence.
- Assumption worked past: the round-1 base runs (steps 1-3, 6, 7, and `BASE_RUN`) stay the baseline. The correction
  commit changed no code, test, register or corpus file.
- Readiness (a)-(e) above still hold.

## Round 2 work

- Red gate on the base (`77a18ba0`): `test_t_aud_370_unclassified_member` fails with
  `AssertionError: assert 'UNCLASSIFIED' in {...}`; `test_t_aud_370_unclassified_has_no_family` fails with
  `AttributeError: type object 'ChemicalSignature' has no attribute 'UNCLASSIFIED'`;
  `test_t_aud_370_unclassified_is_no_evidence` fails with `ValueError: 'UNCLASSIFIED' is not a valid ChemistryState`.
- R1-R5 applied as written. Targeted runs after the change: `test_contracts.py` + `test_family_map.py` 43 passed. The
  four comlab files (shim, schema_v2, test_vocabulary, the e2e surface test) 96 passed.
- R3 mutant (the two R3 lines deleted): the shim test fails with
  `assert <ChemistryState.UNCLASSIFIED: 'UNCLASSIFIED'> is None`. R3 is back; the diff shows both lines.
- Step 1: `3 failed, 280 passed, 2 skipped, 4 deselected`. Step 2: `1002 passed, 5 skipped` (P2 + 1 NEW);
  `case_library.html` restored. Step 3: `200 passed`.
- py_compile, `ruff check` and `ruff check --select S`: clean on the 11 touched `.py` files. pyright printed no
  summary line, so it counts as NOT RUN.
- Committed as `6b9322ff` on `audit-T-AUD-370` (WIP: the commit message says it is blocked).
- For the mutant restore I used a `/tmp` copy, not `git restore`. The file matches the intended diff (shown above), and
  the copy is deleted.

## Blocked (round 2)

Hard hand-back. Record: `progress_notes/T-AUD-370.blocker.02.json` (validator `OK`, `prior_record` round 1).

1. CONTRADICTION: R1 makes three GASLab tests fail. All three are outside the write scope:
   - `tests/unit/test_ontology.py::test_34_fault_entries`: `set(fault_keys) == {e.value for e in ChemicalSignature}`,
     missing `UNCLASSIFIED`.
   - `tests/unit/test_resolution.py::test_no_orphan_after_resolution`: `for name in ChemicalSignature: assert name.value
     in faults`.
   - `tests/unit/test_rule_engine_reachability.py::test_all_chemical_signature_values_reachable`: `Seen: 34/35.
     Deferred: []`.
   R4 (task line 84) says to leave `test_ontology.py` and `test_resolution.py` because they "count ontology faults, not
   the enum". But these asserts compare against the enum. R4 also says "Any other failing test is a hand-back (hard)".
   Settling command: the gaslab suite run in the record.
   Possible ruling (Cowork's choice): add the three test files to the write scope and exclude `UNCLASSIFIED` as R4 does
   for `test_family_map` (`set(ChemicalSignature) - {ChemicalSignature.UNCLASSIFIED}`). For the reachability test,
   use `DEFERRED_UNREACHABLE` until T-AUD-372 lands.

Not done: steps 4-7 after the change, R6 (registers), commits 2 and 3.

## VERIFICATION GATE (round 2, superseded by round 3)

Run on HEAD `6b9322ff` (R1-R5; R6 not run), 2026-12-10T08:29Z. Verdict: **BLOCKED**.

| step | expected | got | status |
|---|---|---|---|
| 1 | `passed`, no `failed` | `3 failed, 280 passed, 2 skipped, 4 deselected` | FAIL (hand-back, blocker.02) |
| 2 | `passed`, no `failed` | `1002 passed, 5 skipped` | PASS |
| 3 | `passed`, no `failed` | `200 passed` | PASS |
| 4 | counts equal to the base run | 94 / 175 / 10 / 131 / 75 / 5, same as `20261210_092123` | PASS |
| 5 | only `compared 314` | `compared 314` (base vs `20261210_092910`), no case line | PASS (P5 = 0 holds) |
| 6 | four `CLAIMS OK` | comlab `CLAIMS FAIL 61`, gaslab `CLAIMS FAIL 18`, rest OK, vinlab OK | FAIL: all 79 are `drift` in files I edited (shim 54, contracts 18, schema_v2 7). R6 resync, not run, fixes this |
| 7 | `OK facts` | `OK facts: 2087 facts, 3803 claims` | PASS |
| 8 | nothing | 4 untracked hand-back files | FAIL (commits 2 and 3 not done) |

Absent the previous decisive failure: the round-1 guard refusal is gone; all 13 R1-R5 writes went through `Edit` or
plain file writes, with no refusal.

## CODE REVIEW (round 2, superseded by round 3)

Scope: `git diff 77a18ba0..6b9322ff`, 13 files. Verdict: **CLEAN** on the diff; the row is BLOCKED by step 1.
- Scope (blocking): every changed line traces to R1-R5. No file outside `### Files to touch ###` changed. Nothing in
  the out-of-scope list (`rule_engine.py`, other vocabulary copies) was touched.
- Contracts (blocking): the COMLab member carries `consumer: registry integration_shim no chemistry evidence`, as R1
  says. Anti-orphan: `ChemistryState.UNCLASSIFIED` is read in `integration_shim.py`; `ChemicalSignature.UNCLASSIFIED`
  is read in `test_family_map.py`. No production emitter yet, by design (T-AUD-372).
- Provenance: no new numeric literal at a boundary.
- Boundaries: no cross-lab import added; the test imports `registry.schema_v2` the way its sibling tests do.
- Behaviour: R3 sits after the try/except inside the `chem_raw is not None and sample_validity != "INVALID"` branch,
  so a VALID `UNCLASSIFIED` reading gives `None`. The mutant proves the line is needed.
- Tests: the 3 NEW tests went red on the base and green after. The PIN changes are exactly the R4 list.
- Finding (blocking for the row, not the diff): 3 GASLab tests outside the scope assume every enum value is an
  ontology fault and reachable (blocker.02).

## Round 3 (redispatch 2026-12-10T08:31:33Z)

- Correction `278995c1` (B28) adds three GASLab test files to the write scope, with an exclusion rule for each. HEAD
  was `278995c1`; the three enums now count 1 `UNCLASSIFIED` each, from my commit `6b9322ff`. That is the expected
  carry-over, not a mismatch.
- Assumption worked past: `BASE` stays `77a18ba0`, the last commit before any code change, so R6 and criterion 2
  measure the whole change. With HEAD as `BASE`, R6 would see no movement from the R1-R5 commit.
- B28 applied: `test_ontology.py` uses `{e.value for e in ChemicalSignature if e is not ChemicalSignature.UNCLASSIFIED}`
  and keeps the 34 count. `test_resolution.py` skips `UNCLASSIFIED` in its loop and keeps the 34 count.
  `test_rule_engine_reachability.py` sets `DEFERRED_UNREACHABLE = {"UNCLASSIFIED"}` with the comment the task gives.
  Commit `5543bfe8`.
- R6 dry runs, all 19 registers, `--base 77a18ba0`: no GONE line. CHANGED lines: C1640 and C1643 (OBD_VOCABULARY §17
  heading and note) and C0904 (GAS_VOCABULARY §3 heading); all three are R5 edits. Moved: comlab-code 61, comlab-docs
  78, gaslab-code 18, wiki 291. The other 15 registers did not move.
- Soft hand-back (`T-AUD-370.blocker.03.json`, validator `OK`): `--apply` of comlab-code and gaslab-code also rewrites
  `codeaudit/crosscheck_comlab.csv` (30 rows) and `crosscheck_gaslab.csv` (18 rows). Neither is in
  `### Files to touch ###`. Task line 174 says: "name it and skip its apply". I undid both applies with `git restore` on
  the six CSVs. I applied comlab-docs and wiki and committed them (`eeb9f9dc`). Step 7 stayed `OK facts`, so no FACTS
  rebuild.
- Effect: step 6 prints `CLAIMS FAIL` for comlab (61) and gaslab (18). All of these are drift in the edited code
  files, and the two skipped applies re-key them.

## VERIFICATION GATE

Run on HEAD `eeb9f9dc`, 2026-12-10T08:34Z. Verdict: **CLEAN-WITH-FINDINGS**. Step 6 is red for the soft hand-back
(blocker.03), which the task's own rule creates. Every other step is green.

| step | expected | got | status |
|---|---|---|---|
| 1 | `passed`, no `failed` | `283 passed, 2 skipped, 4 deselected` (P1 281 + 2 NEW) | PASS |
| 2 | `passed`, no `failed` | `1002 passed, 5 skipped` (P2 1001 + 1 NEW) | PASS |
| 3 | `passed`, no `failed` | `200 passed` (P3) | PASS |
| 4 | counts equal to the base run | 94 / 175 / 10 / 131 / 75 / 5, same as `20261210_092123` | PASS |
| 5 | only `compared 314` | `compared 314` (base vs `20261210_093407`), no case line | PASS (P5 = 0) |
| 6 | four `CLAIMS OK` | comlab `CLAIMS FAIL 61`, gaslab `CLAIMS FAIL 18`, rest OK, vinlab OK | FAIL: skipped applies (blocker.03) |
| 7 | `OK facts` | `OK facts: 2087 facts, 3803 claims` | PASS |
| 8 | nothing | checked after commit 3 (see RESULT) | see RESULT |

Absent the previous decisive failures: the round-1 guard refusal is gone, and the round-2 step 1 failures (3 failed)
are gone (0 failed). Other gates: py_compile and ruff (plain and `--select S`) clean on all 14 touched `.py` files.
pyright on the 5 production files: `0 errors, 0 warnings, 0 informations` (exit 0).

## CODE REVIEW

Scope: `git diff 77a18ba0..eeb9f9dc` minus the task and authoring files. Verdict: **CLEAN**.
- Scope: every changed line traces to R1-R5, B28 or R6. The crosscheck CSVs are not in the diff. The out-of-scope
  list holds: no `rule_engine.py`, no other vocabulary copy, and no `run_suite.py` or `resync_register.py` edit.
- Contracts: the COMLab member names its consumer (`registry integration_shim no chemistry evidence`). Anti-orphan:
  `ChemistryState.UNCLASSIFIED` is read in `integration_shim.py`, and `ChemicalSignature.UNCLASSIFIED` in four GASLab
  tests. No production emitter, by design (T-AUD-372).
- Behaviour: R3 is proven by the mutant. B28 keeps the 34-box ontology counts, so a lost ontology box still fails.
- Tests: the 3 NEW tests went red then green, and the PIN changes are exactly the R4 + B28 list. No assertion was
  weakened beyond the stated exclusions.
- Finding: step 6 stays red until Cowork puts the two crosscheck CSVs in scope and applies the code registers.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + baseline + hand-back | 2026-12-10T08:20:30Z | 2026-12-10T08:23:35Z | 3.1 | ABSENT |
| redispatch: R1-R5, red/green, mutant, hand-back | 2026-12-10T08:25:14Z | 2026-12-10T08:28:21Z | 3.1 | ABSENT |
| finish-line verification (steps 4-8) | 2026-12-10T08:28:21Z | 2026-12-10T08:29:46Z | 1.4 | ABSENT |
| redispatch 2: B28, R6, verification, close | 2026-12-10T08:31:33Z | 2026-12-10T08:35:43Z | 4.2 | ABSENT |
