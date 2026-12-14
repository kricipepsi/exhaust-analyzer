# T-AUD-818 progress note

BASE = `a112cbca` (branch `audit-T-AUD-fixes-20261211`). First action started 2026-12-14T22:52:12Z.

## Baseline (Verification on BASE)

```
== 1  REPRO D5 DNA / VIN unticked: no 'Primary symptom (Tier 1)' widget vs shown always (FieldMap section 4.4 'always'; CHARTER B1)
== 2  REPRO D1 raw_inputs has no 'triage' for a selected symptom with dna_module=False vs triage preserved regardless of dna_module (CHARTER B1)
== 3  144 passed in 30.48s
== 4  282 passed in 56.55s
== 5  (empty: git status --porcelain printed nothing)
```
Preconditions: `checked`, no `MISSING` line.

## Readiness challenge

- (a) Starting state matches: `git status --porcelain` empty, branch `audit-T-AUD-fixes-20261211`, HEAD `a112cbca`; all 4 precondition paths exist; baseline counts 144 / 282 as the task states.
- (b) Fails for the intended reason: probe D5 REPRO (no Tier 1 selectbox with DNA / VIN unticked, `app.py:434 if dna_module:`), probe D1 REPRO (`ui_payload.py:1060 if widgets.get("dna_module"):` drops triage). New-test red lines are recorded below under `## Red gate`.
- (c) Independent expected value: with `dna_module=False`, tier 1 "🔧 Rough Idle / Shudder", tier 2 "Surging / hunting idle", Always, Running, the triage must be `tier_1=rough_idle_shudder`, `occurs_during=always`, `engine_state=running`, `load_state=idle` (maps `TIER1_UI_TO_INTERNAL`, `OCCURS_UI_TO_INTERNAL`, `ENGINE_STATE_UI_TO_INTERNAL`); the test asserts these, not merely key presence.
- (d) No contradiction blocks: R2 and R3(c) are reconciled by the gate `dna_module or tier 1 selected` (see Assumptions).
- (e) Teach-back: the Primary Symptom expander renders with or without DNA / VIN ticked, and `build_diagnose_payload` keeps `triage` when a tier-1 symptom is selected even with `dna_module=False`. The decisive checks are probes D5 and D1 turning NOREPRO and the new test file's (a) AppTest and (b) payload tests, which fail when either conditional is restored.

## Assumptions worked past

1. R3(c) "no symptom selected: no triage" is read for `dna_module=False` (the complement of (b)). With `dna_module=True` the base emits a partial triage (`occurs_during`, `engine_state`, `load_state`) even with no tier 1; `composition.py:231-232` (`_gasless_non_starter`, `cranking=`) reads `engine_state` from it. Dropping that would be a behaviour change outside R2, so the new gate is `dna_module or tier_1 selected`: DNA-ticked behaviour is unchanged. Also keeps `test_ui.py::test_widget_to_payload_untouched_absent` (dna False, no triage) green.
2. Success criterion 3 (`git diff $BASE --stat` lists only this row's paths): a parallel row (T-AUD-820) committed 3 commits on the same branch during this session (`84e35814`, `ded13965`, `3a402a5b`), and other rows have uncommitted lab files. The literal command therefore lists their paths too. Verification step 5 allows parallel-row lines, so this row's scope is shown with `git show --stat 7851d4c8` (3 paths, all in `### Files to touch ###`). Not a hand-back: recorded here only, per the blocker skill ("an assumption you can record and work past").
3. Test (c) is a guard, not NEW: it passes on BASE (dna False with no symptom already sends no triage). It pins R3(c) against the widened gate.

## Signatures

No signature changes. `build_diagnose_payload(widgets: dict[str, Any]) -> dict[str, Any]` unchanged; only the triage gate condition changes. `app.py`: the Primary Symptom block moves out of `if dna_module:` (dedent by 4).

Approach chosen: widen the gate to `dna_module or t1 selected`. Rejected: remove the gate entirely (emits `{"load_state": "idle"}` with no symptom and dna False, breaking R3(c) and `test_widget_to_payload_untouched_absent`).

## Red gate (new tests on BASE, before the code edit)

```
E       AssertionError: assert 'Primary symptom (Tier 1)' in ['Fuel-sys status', 'Fuel-system status', ...]   <- test_a (R1)
E       KeyError: 'triage'                                                                                      <- test_b (R2)
2 failed, 1 passed in 2.73s   (test_c guard passes on BASE)
```

## Mutants (copies under C:/4DApp/recheck/T-AUD-818-mutant-{app,payload})

- app.py `if dna_module:` restored around the symptom block: `FAILED test_a_symptom_widget_renders_with_dna_unticked`, 1 failed, 2 passed.
- ui_payload.py gate restored to `if widgets.get("dna_module"):`: `FAILED test_b_symptom_without_dna_keeps_triage`, 1 failed, 2 passed.

## Incident

While running pyright I ran `git stash -q -- apps/ui/app.py apps/ui/ui_payload.py` by mistake. `git stash show --stat` showed only those 2 files (my edits); `git stash pop` restored them at once; `git stash list` is empty. No other file was touched.

## VERIFICATION GATE

```
== 1  NOREPRO D5
== 2  NOREPRO D1 triage={'tier_1': 'rough_idle_shudder', 'tier_2': 'surging_hunting_idle', 'occurs_during': 'always', 'engine_state': 'running', 'load_state': 'idle'}
== 3  147 passed in 23.70s   (base 144 + 3 new; no failed, no error)
== 4  282 passed in 56.34s   (unchanged)
== 5  no line for this row's files; parallel-row lines only (labs/gaslab/*, T-AUD-803/814 notes, test_t_aud_673_d1_vvt_dtc_gated.py)
```
Previous decisive failures absent: `REPRO D5` and `REPRO D1` no longer print.
Task-end gate: compile OK (ast parse); `ruff check` All checks passed; `ruff --select S`: S110 at app.py:153 pre-existing (not a changed line), S101 pytest asserts in the new test (same as every sibling test); pyright 0 errors, 0 warnings; deployed-layout import `import ok`; `audit/tools/isolation.py` `violations: 0`. `bash audit/tools/baseline.sh`: NOT RUN (not in this task's Verification; suites 3 and 4 cover the touched files).
Verdict: CLEAN.

## CODE REVIEW

- Scope: commit `7851d4c8` touches only `apps/ui/app.py` (dedent of the Primary Symptom block, one `if` removed; `git diff -w` shows only that line), `apps/ui/ui_payload.py` (t1 lookup hoisted above the gate, gate `dna_module or t1_internal`), and the new test. No drive-by edit.
- Contracts: no new payload field; `triage` keys unchanged. Anti-orphan: no new name.
- Provenance: no new numeric literal.
- Boundaries: no lab import added.
- Tests: no network; AppTest runs the local app.
- Behaviour: DNA-ticked payload is unchanged (same gate branch). DNA-unticked with no symptom still sends no triage. Note: with DNA unticked and no symptom, an `engine_state` "Won't start" choice is not sent (no triage); this follows R3(c).
Findings: none blocking.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + baseline | 2026-12-14T22:52:12Z | 2026-12-14T22:53:30Z | 1 | ABSENT |
| implement + verify + commit 1 | 2026-12-14T22:53:30Z | 2026-12-14T22:58:20Z | 5 | ABSENT |
| note + result + commit 2 | 2026-12-14T22:58:20Z | see RESULT finish line | see RESULT | ABSENT |

The phase boundary 22:53:30Z is approximate (no clock read there); total from the clock reads is in the RESULT.
