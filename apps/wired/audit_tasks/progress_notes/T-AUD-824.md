# T-AUD-824 progress note — wire Stage D `PowerLossAnalytics.compute()` into `FaultAtlasRouter.route()`

Task: `apps/wired/audit_tasks/T-AUD-824_logic_fix_stage_d_power_loss_824(3).md` (plan: REQUIRED).
Phase: plan stop. No source or test file is edited. Blocker record: `progress_notes/T-AUD-824.blocker.json`.

## Baseline (First action, Preconditions, Verification on BASE)

```
$ cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD
?? apps/wired/audit_tasks/progress_notes/T-AUD-809.blocker.json
?? apps/wired/audit_tasks/progress_notes/T-AUD-809.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-815.blocker.json
?? apps/wired/audit_tasks/progress_notes/T-AUD-815.md
audit-T-AUD-fixes-20261211
59c15bbe                                  <- BASE
$ (Preconditions loop) -> checked         (no MISSING line)
```

Ledger: `T-AUD-823 ... done ... ACCEPT 2026-12-14` (`PROGRESS.md:88`), so the start condition holds.

Verification on BASE (run 2026-12-14 ~23:28Z):

```
# 1. REPRO D11 kinetic_power_loss_pct=0.0 vs PowerLossAnalytics.estimate_kinetic_loss=19.4
# 2. 1178 passed, 5 skipped in 10.92s          (task expects 1150 passed, 5 skipped)
# 3. 284 passed in 48.59s                      (task expects 282 passed)
# 4. git status --porcelain:
 M apps/ui/ui_payload.py
 M labs/comlab/comlab/core/lab_pipeline_aggregator.py
 M labs/comlab/comlab/schemas/response.py
 M labs/comlab/comlab/schemas/vocabulary.py
 M labs/comlab/docs/Vocabulary/OBD_VOCABULARY.md
 M labs/comlab/tests/unit/test_abort_incomplete.py
 M labs/comlab/tests/unit/test_vocabulary.py
?? apps/ui/tests/test_t_aud_819_not_assessed_banner.py
?? apps/wired/audit_tasks/progress_notes/T-AUD-819.md
?? labs/comlab/tests/unit/test_t_aud_671_d1_abort_not_assessed.py
```

The step-4 lines appeared during my run: they belong to the parallel row T-AUD-819 (its note and its test file
name it). I leave them alone. Its `response.py` diff adds `"NOT_ASSESSED"` to `SeverityLit`; that is relevant to the
absent-gas decision below.

**The branch moved during this session.** At the plan stop, HEAD is `5f0769af`. Seven commits from parallel rows
landed on top of BASE (`git log --oneline 59c15bbe..HEAD`), including `334cfbc5 fix(T-AUD-819): aborted session
reports NOT_ASSESSED severity` (that row's `response.py`/aggregator edits are now committed). On redispatch, I re-cut
BASE from the HEAD at that time and re-measure the step 2/3 counts.

## Readiness challenge

- (a) Starting state: branch and preconditions match; BASE `59c15bbe`. The suite counts do not match (comlab 1178/5
  vs 1150/5; wired 284 vs 282) and a parallel row (T-AUD-819) has uncommitted comlab edits in the same tree. SOFT
  (STATE-MISMATCH): I take the measured counts as the base; the reviewer can re-measure.
- (b) The probe fails for the intended reason: `REPRO D11 kinetic_power_loss_pct=0.0 vs ...=19.4`. The cause is
  `registry/integration_shim.py:1588` (`"kinetic_power_loss_pct": 0.0` literal), and `route()`
  (`fault_atlas_router.py:338-570`) never reads `self._analytics` (grep: `_analytics` occurs only at lines 156/159).
- (c) Independent value: probe gas `gas_hc=950, gas_o2=3.2, gas_co=0.7, lambda_chem=1.1118`, `cylinder_count=3`.
  λ 1.1118 > 1.05 and O2 3.2 > 2.0, so the ignition path: raw = 3.2·4.5 + 0.095·1.2 = 14.514; ·4/3 = 19.352 → 19.4.
  Equal to the probe's 19.4.
- (d) **Contradiction found — HARD.** R2/R3(b) need `kinetic_power_loss_pct = None` for absent gas.
  `response.py:128` is `kinetic_power_loss_pct: float = Field(..., ge=0.0, le=100.0)`: the schema does not allow
  None, and `response.py` is not in `### Files to touch ###`. Per R2 this is hand-back stop (b) naming the schema
  field `PerformanceAnalytics.kinetic_power_loss_pct`. R3(b) cannot pass in scope. R1/R3(a) are implementable.
- (e) Teach-back: `route()` calls `self._analytics.compute(...)` for a request that has a gas sample and puts its
  `kinetic_power_loss_pct` into the output in place of the shim's fixed 0.0. The decisive check is probe D11 printing
  `NOREPRO D11 observed=19.4 expected=19.4`, and a new unit test that fails on BASE when the call is skipped.

## Assumptions worked past

- Base counts: taken as measured (1178/5 comlab, 284 wired), not the task's 1150/282. After-state for step 2 is
  then 1178 + this row's NEW tests (if T-AUD-819 is still uncommitted with the same files at that time).
- Severity: the plan keeps the shim's `severity_level` (see Plan, choice C2). Recorded as a choice, not a stop.

## Plan

### R1 — the arguments of `compute()` and where `route()` gets them

`compute(request, cylinder_count, downstream_o2_present=False, has_catalyst=True, lambda_perception_delta=0.0,
o2_sensor_bias_verdict=None)` (`power_loss_analytics.py:183`). In `route()`, `_req = sanitized.get("request")`.

| argument | source in `route()` | note |
|---|---|---|
| `request` | `_req` (only when `isinstance(_req, OrchestratorInboundRequest)`) | compute reads only `request.gas_lab_output` |
| `cylinder_count` | `_req.metadata.cylinder_count` | required `int` 2-12 (`ingestion.py:153`, wiki 02 §7 "power-loss math"). Same value the probe uses. It can carry wired's `or 4` when the VIN does not decode (`ingestion.py:161` comment); I do not switch to `cylinder_count_decoded` — that would make the probe case depend on VIN decode, and the wiki names `cylinder_count` for power-loss math. |
| `downstream_o2_present` | `_req.vehicle_dna.emissions.downstream_o2_present` if `_req.vehicle_dna` is not None, else the default `False` | wiki 07 §STAGE_D: catalyst index "only when `downstream_o2_present`"; `False` gives `None` (not computed), which is an honest absent. Not used in the output (C1). |
| `has_catalyst` | `_req.has_catalyst` | request field, default True per schema (`ingestion.py:536`). |
| `lambda_perception_delta` | `sanitized["perception_result"].lambda_perception_delta` if present, else the default `0.0` | the aggregator overwrites this field after `route()` (`lab_pipeline_aggregator.py:519-526`), so it is pass-through only. The 0.0 default is not output by this change (C1). |
| `o2_sensor_bias_verdict` | `perception_result.bias_verdict.value` if present and not None, else `None` | same as above. |

### Code change (`fault_atlas_router.py`, `route()` only)

After `v2_result = OrchestratorFinalUIOutput(**v2_output)` and before the catalyst override, when
`isinstance(_req, OrchestratorInboundRequest) and _req.gas_lab_output is not None`: call
`self._analytics.compute(...)` with the arguments above and `model_copy` the `performance_analytics` with
`kinetic_power_loss_pct=stage_d.kinetic_power_loss_pct`. The catalyst override then runs on the updated block (it
copies `kinetic_power_loss_pct`, `fault_atlas_router.py:298`). About 15 lines. Signatures, return types and raised
exceptions are unchanged; `compute` raises nothing on a validated `GasLabPayload` (all four gas fields are required,
`ingestion.py:182-187`).

### Choices the task leaves open

- **C1 — which fields of the Stage D block to take.** Taken: `kinetic_power_loss_pct` only (the Goal's field).
  Rejected: replace the whole block. `catalyst_efficiency_index_pct` stays the shim's `None`: the task's Out of scope
  says a change to the shim's catalyst path is a new row, and the plan names it here. `lambda_perception_delta` and
  `o2_sensor_bias_verdict` are owned by the aggregator (it overwrites them).
- **C2 — `severity_level`.** Taken: keep the shim's verdict-based severity (`integration_shim.py:1567`: no-fault →
  OPTIMAL, fault → WARNING). Rejected: Stage D's `_map_severity` bands (≥20 % CRITICAL, ≥10 % WARNING). Wiki 07
  §STAGE_D lists `severity_level` as a Stage D output, so the rejected option has a wiki basis; but it changes the
  severity of every verdict (a no-fault winner with 12 % loss would become WARNING), which the Goal does not ask for.
  **Cowork: please rule C2.** If you rule the bands, the change is one more field in the same `model_copy`, and the
  test gains one assertion.
- **C3 — absent gas (R2).** BLOCKED, see `## Blocked`. Options for Cowork:
  (i) authorise `response.py:128` → `float | None = Field(default=None, ...)` plus the UI reader `apps/ui/app.py:1083`
  (`f"{analytics.kinetic_power_loss_pct:.1f} %"` crashes on None) and the aggregator copy
  (`lab_pipeline_aggregator.py:520`) — note `response.py` and the aggregator are currently dirty with T-AUD-819 edits,
  so a shared-file sequencing decision is needed; or
  (ii) scope this row to R1/R3(a) only, leave the will_not_start path at the shim's 0.0, and open a new row for the
  schema change; R3(b) is then dropped or turned into a PIN that records the current 0.0 as a known defect.
  I recommend (ii): it ships the measured value now and keeps the schema change in its own reviewed row.

### Tests (`labs/comlab/tests/unit/test_t_aud_671_d11_stage_d.py`, NEW)

- (a) Build an `OrchestratorInboundRequest` with the probe's gas (`gas_hc=950, gas_o2=3.2, gas_co=0.7,
  lambda_chem=1.111752335168352`) and `cylinder_count=3`, run it through `LabPipelineAggregator` (comlab only; no
  `apps/wired` import, so no new R0-2 isolation line), and assert `kinetic_power_loss_pct ==
  PowerLossAnalytics.estimate_kinetic_loss(<same inputs>)` and `== 19.4`. If the request fixture needs more fields
  than the gas block, I reuse the fixture helpers of `tests/unit/test_lab_pipeline_aggregator.py`.
- (b) Per Cowork's C3 ruling.
- Red gate: run (a) on BASE before the code edit; expected failure `assert 0.0 == 19.4`. Mutant: remove the
  `compute` call; (a) fails again. Both lines go in the note.

### Commands and paths they write

| command | writes |
|---|---|
| `$PY -m pytest -p no:cacheprovider -q tests/unit/test_t_aud_671_d11_stage_d.py` (from `labs/comlab`, before and after the edit, and on the mutant) | nothing (`PYTHONDONTWRITEBYTECODE=1`) |
| the four Verification steps | nothing |
| `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath ...`, `py_compile` on the 2 `.py` files | nothing |
| `git add <2 code paths>` then commit 1; `git add <note> <result>` then commit 2 | `.git` on `audit-T-AUD-fixes-20261211` only |

The mutant is a temporary edit of `fault_atlas_router.py` (comment out the `compute` call). I undo it by editing the
line back before commit 1, not with `git restore`, because `git restore` would also drop the uncommitted fix.

### Gates this plan adds

One gate: test (a).
- Checked on: the probe's single case (era1_002 gas, 3 cylinders). Runs over: that one fixture, in the comlab suite
  (`cd labs/comlab && $PY -m pytest -p no:cacheprovider -q`).
- False pass: a fixture whose gas gives 0.0 loss would pass on BASE too; excluded because the red run on BASE must
  fail with `0.0 == 19.4`. A `route()` that computes from the wrong cylinder count passes only if 4/3 scaling
  coincides; excluded by the 3-cylinder fixture.
- False fail: the T-AUD-819 parallel edits to the aggregator change the path (for example, a new NOT_ASSESSED abort)
  before `route()` runs; the test then fails for a reason not of this row. I record it as such if it happens.
- Steps that change what later steps run against: commit 1 changes `route()` for the wired suite (step 3); existing
  tests that assert on `kinetic_power_loss_pct` set it themselves (`test_fault_atlas_router.py:281-372` uses
  `>= 0.0`), so no existing assertion is expected to move. The UI reads the field with `:.1f`, so a non-zero float is
  safe there.

## Blocked

1. **R2 / R3(b) — UNSATISFIABLE in scope (HARD).** `kinetic_power_loss_pct` cannot be `None`:
   `grep -n kinetic_power_loss_pct labs/comlab/comlab/schemas/response.py` →
   `128:    kinetic_power_loss_pct: float = Field(..., ge=0.0, le=100.0)`. `response.py` is not in
   `### Files to touch ###`. Absent gas exists: `ingestion.py:531` `gas_lab_output: GasLabPayload | None = None  #
   T-COMA-2: None only for a will_not_start session`. Schema field named per R2:
   `PerformanceAnalytics.kinetic_power_loss_pct`.
2. **Base counts — STATE-MISMATCH (SOFT).** Step 2 `1178 passed, 5 skipped` (task: 1150); step 3 `284 passed`
   (task: 282). Taken as measured.

Plus the plan gate: stop for Cowork's review of the Plan (C2 and C3 need a ruling).

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + plan | 2026-12-14T23:27:35Z | 2026-12-14T23:31:18Z | 3.7 (223 s, `date -u -d ... +%s` difference) | ABSENT (no context meter in this session) |
| redispatch: implement + verify | 2026-12-14T23:34:51Z | 2026-12-14T23:41:39Z | 6.8 (408 s) | ABSENT (no context meter in this session) |

---

# Redispatch 1 — plan APPROVED (`corrections/T-AUD-824_plan_correction_1.md`)

Rulings: C2 keep the shim severity; C3 option (ii): R2/R3(b) move to T-AUD-922 (no R3(b), no 0.0 pin); mutant skips
both the `compute` call and the `model_copy`. The correction has no `### Plan-time digest ###` table.

Baseline at redispatch (2026-12-14T23:34:51Z): branch `audit-T-AUD-fixes-20261211`, **BASE `287747ed`**.

```
# 1. REPRO D11 kinetic_power_loss_pct=0.0 vs PowerLossAnalytics.estimate_kinetic_loss=19.4
# 2. 1179 passed, 5 skipped in 13.11s
# 3. 284 passed in 42.54s
# 4. (parallel rows, left alone)
 M labs/gaslab/gaslab/resolution.py
?? apps/wired/audit_tasks/progress_notes/T-AUD-808.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-824.blocker.json
?? apps/wired/audit_tasks/progress_notes/T-AUD-824.md
?? labs/gaslab/tests/unit/test_t_aud_673_d6_persistent_lean.py
```

## Readiness challenge (redispatch)

- (a) Starting state: branch matches, preconditions `checked`, BASE `287747ed`. Counts 1179/5 and 284 are the measured
  base (soft STATE-MISMATCH with the task's 1150/282, already in the blocker record). Parallel-row lines: gaslab
  (T-AUD-673 D6 test) and T-AUD-808's note.
- (b) New test red on BASE for the intended reason:
  `E       AssertionError: assert 0.0 == 19.4` (`tests\unit\test_t_aud_671_d11_stage_d.py:40`, `1 failed in 0.74s`).
- (c) Independent value 19.4 (derivation above) equals the test's `estimate_kinetic_loss(...) == 19.4` assertion.
- (d) No contradiction left: Cowork's correction removes R2/R3(b) from this row.
- (e) Teach-back: `route()` calls `self._analytics.compute(...)` for a request with a gas sample and copies its
  `kinetic_power_loss_pct` into the output. Decisive check: probe D11 prints `NOREPRO D11 observed=19.4 expected=19.4`
  and the new test passes, and fails again with the call and copy skipped.

Assumptions worked past (redispatch): the `### Rulings that bind ###` text still lists R2/R3(b); I follow the
correction (header: "implement it as this task's criteria now state it").

## Implementation log (redispatch)

- Red: `test_route_reports_stage_d_kinetic_power_loss` on BASE → `AssertionError: assert 0.0 == 19.4`.
- Code: `route()` calls `self._analytics.compute(...)` when the request has a gas sample and copies only
  `kinetic_power_loss_pct` into `performance_analytics`, before the catalyst override (`fault_atlas_router.py:562-588`).
- **Plan path defect found by pyright and corrected.** The plan said `_req.vehicle_dna.emissions.downstream_o2_present`;
  `VehicleDNA` has no `emissions` (it is on `VinDNA`, `ingestion.py:99`; `VehicleDNA.vin_dna`, `ingestion.py:143`).
  pyright: `fault_atlas_router.py:570:38 - error: Cannot access attribute "emissions" for class "VehicleDNA"`. The
  code uses `_req.vehicle_dna.vin_dna.emissions.downstream_o2_present`. wired does not send `vehicle_dna` (no
  `vehicle_dna=` in `apps/wired/wired/*.py`), so no suite reached that branch: I added a second test
  (`test_vehicle_dna_request_reaches_stage_d`) on the vehicle_dna inbound shape. With the plan's wrong path it fails
  with `AttributeError: 'VehicleDNA' object has no attribute 'emissions'`; on BASE it fails with `assert 0.0 == 19.4`.
- Mutant (correction 01): the Stage D `if` set to `if False and ...` (skips both the call and the `model_copy`):
  `2 failed` — both `AssertionError: assert 0.0 == 19.4`. Restored (`grep -c MUTANT` → 0) before commit 1.
- Green: `2 passed in 0.50s`.

## VERIFICATION GATE

Run after commit 1 (`0cb2b321`), from `C:/4DApp/repo`:

| step | expected | observed | verdict |
|---|---|---|---|
| 1 probe D11 | `NOREPRO D11` | `NOREPRO D11 observed=19.4 expected=19.4` (base: `REPRO D11 kinetic_power_loss_pct=0.0 vs ...=19.4`) | PASS |
| 2 comlab | base + NEW, no failed/error | `1185 passed, 5 skipped`. Base 1179 (at `287747ed`) + 4 from T-AUD-826's `registry/tests/test_t_aud_672_d12_maf_rpm_floor.py` (committed during this run) + 2 NEW. Without the 2 NEW: `1183 passed, 5 skipped, 2 deselected` | PASS |
| 3 wired | unchanged from base | `284 passed` (base 284) | PASS |
| 4 status | nothing for this row after its commits | before commit 2: only this row's note and blocker record (`??`); after commit 2: none | PASS |

Task-end gates: `py_compile` both files → compiled; `ruff check` both → `All checks passed!`; `ruff --select S`
router → `All checks passed!` (test file: S101 `assert` only, as every pytest file); pyright router → 0 errors;
pyright test → 3 errors `"mock_*_lab" is unknown import symbol`, the same 3 errors pyright gives on the existing
`tests/e2e/test_pipeline_round_trip.py:19` (pre-existing import pattern, not this row); deployed-layout import
`from wired import diagnose` → `import ok`; `audit/tools/isolation.py` → `violations: 0`. `baseline.sh` NOT RUN
(steps 2-3 cover the two suites that reach the touched file). Anti-orphan: no new field, key or function.

Verdict: **CLEAN-WITH-FINDINGS** (pre-existing pyright import finding on the test-fixture import pattern).

## CODE REVIEW

- Scope: commit `0cb2b321` touches only `fault_atlas_router.py` (+27) and the NEW test (+55). No shim, schema,
  aggregator or probe edit. PASS.
- Contracts: no new field. `kinetic_power_loss_pct` already has its reader (aggregator copy, UI `app.py:1083`). PASS.
- Provenance: the two fallbacks (`False`, `0.0`) are `compute()`'s documented defaults, cited `lld: §7` inline; the
  aggregator overwrites both perception fields. PASS.
- Boundaries: no cross-lab import; the test imports only comlab and its own fixtures. PASS.
- Ordering: Stage D runs before the catalyst override, which copies `kinetic_power_loss_pct` (`:298`), so a forced
  CRITICAL keeps the measured loss. PASS.
- Known residue (ruled out of scope): will_not_start (no gas) still reports the shim's 0.0 → T-AUD-922.
  `severity_level` stays verdict-based (C2), so a 25 % loss on a fault verdict shows WARNING, not CRITICAL.
