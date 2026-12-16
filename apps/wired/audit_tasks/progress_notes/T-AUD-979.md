# T-AUD-979 — progress note

Task: `repo/apps/wired/audit_tasks/T-AUD-979_lean_vs_o2_bias_high_979(3).md` (plan: REQUIRED). This session is the plan pass: no repo file outside this note and its `.blocker.json` is edited.

## Baseline (First action, Preconditions, Verification 2-3 on base)

```
$ cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD
audit-T-AUD-fixes-20261211
fc72f72a                                   # BASE = fc72f72a; git status printed no line
$ (preconditions loop + two grep -c)
1
1                                          # no MISSING line
$ # Verification 2 (labs/gaslab, venv python)
384 passed, 1 skipped, 4 deselected in 36.50s
$ # Verification 3
grep -n "T-AUD-979" labs/gaslab/gaslab/data/gas_lab_ontology.yaml   -> no line (rc=1)
$ # Verification 1: tests/unit/test_t_aud_979_lean_vs_o2_high.py is absent on base (no tests ran)
```

## Readiness challenge

- (a) Starting state matches: clean tree, branch `audit-T-AUD-fixes-20261211`, BASE `fc72f72a` (descends from `bba61c16`), suite `384 passed, 1 skipped, 4 deselected` = P3; preconditions `1`/`1`.
- (b) The new test fails for the intended reason on BASE (simulated on an unmodified copy, `recheck/T-AUD-979/r0`): cases (a) at co2 13.2-13.5 fail. WIDEBAND gives `O2_SENSOR_BIASED_HIGH` (the calibrated box catches λ 1.12-1.15; LEAN co2 max 13.0 excludes the reading), and NARROWBAND gives `UNCLASSIFIED` (only `EGR_STUCK_OPEN` matches, and its DNA gate drops it). Failure lines are below.
- (c) Independent expected value: dry mass balance (Brettschneider `lambda_chem`) for hc 100, co 0.05, co2/o2 13.5/2.5, 13.4/2.6 and 13.2/2.9 gives λ 1.123, 1.130 and 1.147. All three sit inside LEAN (co2 ≤ 13.6, o2 ≥ 2.5, λ ≥ 1.05) and inside the new O2-high box (co2 11.3-14.6, o2 1.1-5.5, λ 1.05-1.33) and the WIDEBAND box (λ 1.12-1.18, o2 ≤ 3.5). So both boxes match, and only the trim can decide: none or +15 gives LEAN, -15 gives O2_HIGH. This agrees with the test expectations.
- (d) No contradiction blocks the work. One soft STALE-ANCHOR on P2 (`.blocker.json`, `stopped: false`). One gap that the plan decides (Decision D1): R1 also opens O2_HIGH to an `EXHAUST_AIR_LEAK` reading, and a separator that acts on the pair only cannot fix that.
- (e) Teach-back: R1 widens LEAN co2 to 13.6 and moves the O2_SENSOR_BIASED_HIGH box to the GASWIKI-05 vector, and a fuel-trim separator in `classify` makes O2_HIGH win only on a trim below -8 % (GAS_VOCABULARY §10.8 stable_band). The decisive check is the new 26-case file: lean readings give LEAN with no trim or +15 and O2_HIGH with -15 on both sensor types. The gaslab suite must then report `410 passed, 1 skipped, 4 deselected`.

Base failure lines (criterion 2), copy `r0` + new test file:
```
FAILED ...test_a_no_trim_is_lean_mixture[WIDEBAND-13.5-2.5]   (got O2_SENSOR_BIASED_HIGH)
FAILED ...test_a_no_trim_is_lean_mixture[WIDEBAND-13.4-2.6]   (got O2_SENSOR_BIASED_HIGH)
FAILED ...test_a_no_trim_is_lean_mixture[WIDEBAND-13.2-2.9]   (got O2_SENSOR_BIASED_HIGH)
FAILED ...test_a_no_trim_is_lean_mixture[NARROWBAND-13.5-2.5] (got UNCLASSIFIED)
FAILED ...test_a_no_trim_is_lean_mixture[NARROWBAND-13.4-2.6] (got UNCLASSIFIED)
FAILED ...test_a_no_trim_is_lean_mixture[NARROWBAND-13.2-2.9] (got UNCLASSIFIED)
23 failed, 3 passed   (the 3 passes are cases (c) on WIDEBAND: the base calibrated box already says O2_HIGH)
```
The redispatch re-runs these failures on the real BASE checkout before the first edit.

## Assumptions worked past

- P2's `grep -A7` stops at the o2 line, so the nox and lambda values it pins are not in its output. `grep -A9` confirms all six values at lines 288-293. This is soft and is recorded in `T-AUD-979.blocker.json`.
- "Negative trim" is read as trim below the GAS_VOCABULARY §10.8 `stable_band` (`< -8.0`), not as `< 0`. A trim between -8 and +8 is normal closed-loop wander and is not evidence that the ECU leans the engine. The R3 values ±15 sit outside the band on both sides.
- The simulation ran on copies of `labs/gaslab` under `C:/4DApp/recheck/T-AUD-979/` with `PYTHONPATH=".;C:/4DApp/repo/harness"`. The unmodified copy `r0` reproduces the base suite exactly (`384 passed, 1 skipped, 4 deselected`), so the copy is a faithful stand-in.

## Plan

### Approach

1. **R1, ontology** (`labs/gaslab/gaslab/data/gas_lab_ontology.yaml`, 5 lines). Each line keeps its comment and appends `; T-AUD-979`:
   - l.129 LEAN `co2: { min: 0.0, max: 13.6 }`
   - l.289 O2_HIGH `co: { min: 0.0, max: 0.3 }`
   - l.290 `co2: { min: 11.3, max: 14.6 }`
   - l.291 `o2: { min: 1.1, max: 5.5 }`
   - l.293 `lambda: { min: 1.05, max: 1.33 }`

   hc (l.288) and nox (l.292) do not change. Verification 3 then prints 5 lines (1 LEAN + 4 O2_HIGH), as expected.
2. **R1, wiki** (`labs/gaslab/wiki/05_fault_atlas_part_a.md` l.49). Change only `CO₂ < 13 %` to `CO₂ ≤ 13.6 % (dry mass balance at O₂ 2.5 %, λ ≈ 1.13)`.
3. **R2, separator** in `labs/gaslab/gaslab/rule_engine.py`. A new helper `_separate_lean_from_o2_bias_high(candidates: list[str], fuel_trim: float | None) -> list[str]` returns a filtered list and raises nothing. `classify()` calls it after `_resolve_candidates` and before the `UNCLASSIFIED` check and `min(..., key=_candidate_rank)`. Its rules, in order:
   - `O2_SENSOR_BIASED_HIGH` is not a candidate: the list is returned unchanged.
   - `fuel_trim < -8.0` (ECU leaning out; `# vocab: GAS_VOCABULARY §10.8 stable_band`): drop `LEAN_MIXTURE`.
   - `fuel_trim is None` and `LEAN_MIXTURE` is not a candidate: the list is returned unchanged (O2_HIGH competes with the other boxes as before).
   - Otherwise (no trim with LEAN present, or a trim of -8 or more): drop `O2_SENSOR_BIASED_HIGH`.

   The rank never sees both members of the pair, so `_candidate_rank` no longer decides this pair. `_calibrate_o2_bias_high_bounds` is not touched and stays the only calibration of the box. `resolution.py` is not edited.

   Boundary cases:
   - `fuel_trim=None`: covered by the rules above.
   - `-8.0` exactly: inside the band, so LEAN wins (strict `<`, mirroring the existing `> 8.0` leak test at rule_engine.py:344).
   - `0.0`: LEAN.
   - Empty candidate list: returned unchanged, and the existing `UNCLASSIFIED` path follows.
4. **R3, tests.** NEW `labs/gaslab/tests/unit/test_t_aud_979_lean_vs_o2_high.py` (draft run: `recheck/T-AUD-979/test_t_aud_979_lean_vs_o2_high.py`). It holds 26 cases:
   - (a) no trim, (b) +15 and (c) -15, each parametrized over WIDEBAND/NARROWBAND × (13.5/2.5, 13.4/2.6, 13.2/2.9): 18 cases. They use hc 100, co 0.05, nox 100, `STABILIZED_IDLE` and the `_dna()` of `test_t_aud_575` with `upstream_o2_type` as a parameter.
   - `test_r1_bound_edge`: 8 cases, one per changed R1 edge (LEAN co2.max; O2_HIGH co.max, co2.min, co2.max, o2.min, o2.max, lambda.min, lambda.max). Each case reads the edge from `load_ontology()`, asserts that it equals the ruling value, and asserts `_signature_matches` at the edge and no match 0.01 beyond it. The other channels are held at a point inside the box.
5. **R3, the existing test that changes.** `tests/unit/test_rule_engine.py::test_o2_bias_calibrated_by_sensor_type`, Reading 4 (l.1360-1365):
   - Reason: `hc 50, co 0.05, co2 14.5, o2 0.5` (λ 1.024) was meant to be "in the default box, outside wideband". R1 moves the default box to o2 ≥ 1.1 and λ ≥ 1.05, so the reading is no longer in either box. That is the intended effect of R1, not a weakened assertion.
   - Fix: change the reading to `co2 14.0, o2 1.3` (λ 1.061). It is in the new default box and outside wideband λ 1.12-1.18, so both assertions are kept as written.
   - Also update the stale bounds in the Reading 3 comment (l.1353-1355). This changes comment text only; the assertion is unchanged.
   - No other test in `test_rule_engine.py` changes.
6. **R4.** No edit to `test_validators.py`. With R1+R2 the collision audit passes unchanged: `test_collision_audit_no_unresolved_overlaps` `1 passed` on copy V2c. The new overlaps (LEAN/O2_HIGH, EXHAUST_AIR_LEAK/O2_HIGH) have a specificity ratio below 0.95, so the audit does not report them. No assertion is loosened.

### Choices this task leaves open

- **D1, the scope of the trim rule.** Taken: V2. A present trim of -8 or more drops O2_HIGH even when LEAN is not a candidate. Rejected:
  - V1 (act on the pair only). After R1, `test_t_aud_673_d10_validity_passed.py::test_bound_leak_unchanged` (NARROWBAND, co 0.2, co2 11.7, o2 4.5, trim +10) classifies O2_HIGH instead of EXHAUST_AIR_LEAK. LEAN is not a candidate there (co 0.2 > 0.1), so V1 leaves it failing, and that file is outside the write scope.
  - V3 (O2_HIGH only with a negative trim): O2_HIGH becomes unreachable with no trim, and `test_rule_engine_reachability.py::test_all_chemical_signature_values_reachable` and `test_validators.py::test_chemical_signature_30_values_emit` fail.

  Physical reason for V2: a sensor biased high makes the ECU lean the engine, so the trim is driven negative. A flat or positive trim contradicts the fault. This follows the Goal sentence "O2_SENSOR_BIASED_HIGH wins only when the fuel trim says the ECU is leaning", applied where trim evidence exists.
- **D2, where the separator sits.** Taken: in `classify()` (rule_engine.py), after `_resolve_candidates`. Rejected: inside `_resolve_candidates`. It gives the same suite result (410 passed), but `ranking.rank_candidates` / `classify_top3` call `_resolve_candidates` with no `fuel_trim` (ranking.py:260; ranking.py is outside the write scope). They would then drop O2_HIGH from the differential even when the vehicle's trim is negative. In `classify()`, the ranked differential is unchanged and keeps both hypotheses. Composition reads the verdict from `classify` with `fuel_trim` (composition.py:597).
- **D3, the threshold.** Taken: `< -8.0`, from §10.8 `stable_band.min`. Rejected: `< 0` (it counts normal closed-loop wander as evidence) and `<= -12.0` `negative_load_cut` (defined for the worn-rings load cut at 2500 RPM, not for sensor bias).
- **D4, the R3 edge cases.** Taken: test the edges on the signature with `_signature_matches`, so each edge can be hit exactly. Rejected: whole-reading `classify` edge cases. λ and the triangle are coupled through `lambda_chem`, so one channel cannot sit on an edge while the others stay inside, and other boxes would decide the winner.

### Rules/gates the plan adds

- **Trim separator** (D1-D3).
  - Checked on: the R3 readings (18 cases) and the full gaslab suite on copy V2c (`recheck/T-AUD-979/V2c`: `410 passed, 1 skipped, 4 deselected`).
  - Will run over: every `classify()` call whose candidate set holds `O2_SENSOR_BIASED_HIGH` (the gaslab suite, and composition via `diagnose()`). Command: Verification 2.
  - False pass: a real biased-high sensor whose trim is not captured (`None`) while LEAN also matches. It classifies LEAN. This is the deliberate, cheaper error (Context: the costly error is "replace the O2 sensor" for a leak).
  - False fail: a biased-high sensor read with a trim between -8 and -0.1. It classifies LEAN or another box.
  - It changes what later steps run against: the `_candidate_rank` input in `classify` only. The ranking path is untouched.
- **Mutants (simulated).**
  - Revert R1, keep R2 (copy `m2`): `23 failed, 3 passed`. All 6 (a), all 6 (b), the 3 NARROWBAND (c) and all 8 edges fail, including (a) at co2 13.2-13.5 as R3 requires.
  - Drop R2, keep R1 (copy `m3`/`r1`): `12 failed, 14 passed`. All (a) and (b) fail on both sensors.
  - R1 only, full suite: `4 failed, 380 passed`: test_lean_mixture_vacuum_leak_normalises, test_o2_bias_calibrated_by_sensor_type, 575 test_b, 673 test_bound_leak_unchanged. With V2 in classify, three of the four pass. Reading 4 is fixed by step 5.

### Commands the redispatch runs, and the paths they write

1. Baseline: First action, then Verification 2-3 (writes nothing).
2. Create the test file. Run Verification 1 on BASE code (expected: the 23 failures above). Writes `labs/gaslab/tests/unit/test_t_aud_979_lean_vs_o2_high.py`.
3. Make the R1 YAML edits and the wiki edit (the two files above). Then the R2 helper and call in `rule_engine.py`. Then the Reading 4 and comment edits in `test_rule_engine.py`.
4. Inner loop on the `.py` files: `$PY -m py_compile`, `py -m ruff check`, `py -m ruff check --select S`, and `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on `rule_engine.py` and the two test files.
5. Verification 1-4. Expected: `26 passed`; `410 passed, 1 skipped, 4 deselected`; 5 `T-AUD-979` lines; porcelain clean after the commits.
6. Commit 1 by pathspec: the ontology, wiki, `rule_engine.py`, the new test and `test_rule_engine.py`. Commit 2: the note and `results/RESULT_T-AUD-979.md`. Neither commit touches `main`, and there is no push.

### Simulated suite result

On copy V2c (R1 + the classify-placed V2 separator + the Reading 4 fix + the new file): `410 passed, 1 skipped, 4 deselected` = 384 + 26. The collision audit gives `1 passed`.

### Remaining risks

- `EGR_STUCK_OPEN` matches the R3 readings and is dropped only by the DNA gate (`egr_equipped=False`). On an EGR-equipped vehicle it competes by rank. That is T-AUD-982's row and is out of scope.
- `ranking.py` has no `fuel_trim`, so its differential order is not trim-aware (D2).

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + plan | 2026-12-15T21:11:01Z | 2026-12-15T21:20:34Z | 9.6 | ABSENT |

PLAN READY

---

# Redispatch (plan: APPROVED, `corrections/T-AUD-979_plan_correction_1.md`)

The correction has no `### Plan-time digest ###` table, so no digest was recomputed.

## Readiness challenge (redispatch)

- (a) Starting state: branch `audit-T-AUD-fixes-20261211`, HEAD `fa8d6657` (Cowork's approval commit on top of `fc72f72a`; `git diff --stat fc72f72a HEAD -- labs/` is empty). `git status --porcelain` showed only this note and its `.blocker.json` from the plan pass. Preconditions: no MISSING, `1`, `1`. BASE for this run = `fa8d6657`.
- (b) The new file (30 cases) fails on BASE code for the intended reason: `24 failed, 6 passed`. All six (a) cases at co2 13.2-13.5 fail (lines below).
- (c) The expected values are as derived in the plan. Added for C1 and C2:
  - C1 reading: `EXHAUST_AIR_LEAK` on base, and the correction says R1 alone gives O2 high.
  - C2 reading co2 14.0 / o2 1.3: λ 1.061 (plan simulation). It is inside the R1 box and outside wideband.
- (d) No contradiction. C2's citation is checked: `labs/gaslab/wiki/05_fault_atlas_part_a.md:115` reads "for λ 1.05–1.33 (−5 to −25 % trim)" under `[T-AUD-969: 963-Q15]`.
- (e) Teach-back: R1 moves the two boxes; `_separate_o2_bias_high_by_trim` in `classify()` gives O2_SENSOR_BIASED_HIGH only on a trim below -5 %. With no trim it leaves LEAN_MIXTURE or EXHAUST_AIR_LEAK to win. The decisive check is the 30-case file green, with the suite at the measured `414 passed, 1 skipped, 4 deselected`.

Base failure lines (criterion 2), real checkout at `fa8d6657` with only the new test file present:
```
FAILED tests/unit/test_t_aud_979_lean_vs_o2_high.py::test_a_no_trim_is_lean_mixture[WIDEBAND-13.5-2.5]
FAILED tests/unit/test_t_aud_979_lean_vs_o2_high.py::test_a_no_trim_is_lean_mixture[WIDEBAND-13.4-2.6]
FAILED tests/unit/test_t_aud_979_lean_vs_o2_high.py::test_a_no_trim_is_lean_mixture[WIDEBAND-13.2-2.9]
FAILED tests/unit/test_t_aud_979_lean_vs_o2_high.py::test_a_no_trim_is_lean_mixture[NARROWBAND-13.5-2.5]
FAILED tests/unit/test_t_aud_979_lean_vs_o2_high.py::test_a_no_trim_is_lean_mixture[NARROWBAND-13.4-2.6]
FAILED tests/unit/test_t_aud_979_lean_vs_o2_high.py::test_a_no_trim_is_lean_mixture[NARROWBAND-13.2-2.9]
... (6 b, 3 NARROWBAND c, c2 at -5.0 exactly, 8 R1 edges)
24 failed, 6 passed in 0.65s
```
On base, 6 cases pass: 3 WIDEBAND (c), 2 C1 (EXHAUST_AIR_LEAK on base, which is the regression guard) and C2 at -6 (the base box already contains that reading).

## Assumptions worked past (redispatch)

- C2 names no sensor type. The C2 cases use NARROWBAND: the wideband box (λ 1.12-1.18) cannot hold λ 1.06, so a WIDEBAND case would test nothing.
- The C2 "-5.0 exactly" case asserts `!= O2_SENSOR_BIASED_HIGH`, as the correction words it, and does not pin a winner.
- The helper's name is `_separate_o2_bias_high_by_trim`, not the plan's `_separate_lean_from_o2_bias_high`. After C1 it also separates the box from EXHAUST_AIR_LEAK.

## Implementation

- `gas_lab_ontology.yaml`: 5 R1 lines (129, 289, 290, 291, 293), each ending `; T-AUD-979`.
- `05_fault_atlas_part_a.md:49`: `CO₂ ≤ 13.6 % (dry mass balance at O₂ 2.5 %, λ ≈ 1.13)`.
- `rule_engine.py`: new `_separate_o2_bias_high_by_trim(candidates, fuel_trim) -> list[str]`, called in `classify()` after `_resolve_candidates` and before the emit step. It raises nothing. Its rules:
  - O2 high absent: the list is returned unchanged.
  - No trim: drop O2 high if LEAN_MIXTURE or EXHAUST_AIR_LEAK is a candidate (C1); otherwise unchanged.
  - Trim below -5.0: drop LEAN_MIXTURE (C2).
  - Any other present trim: drop O2 high.

  `_calibrate_o2_bias_high_bounds` and `resolution.py` are not touched.
- `test_rule_engine.py`: Reading 4 is now co2 14.0 / o2 1.3 (λ 1.061), and the Reading 3 comment bounds are updated. Both assertions are unchanged.
- NEW test file: 30 cases. 18 (a/b/c), 2 C1, 2 C2 and 8 R1 edges.
- `test_validators.py`: not edited. The collision audit passes unchanged inside the 414.

Mutants (copies under `C:/4DApp/recheck/T-AUD-979/`, built from the edited tree):
- `mA`, R1 reverted: `23 failed, 7 passed`. All (a) and (b), NARROWBAND (c) and all 8 edges fail.
- `mB`, separator call removed: `14 failed, 16 passed`. All (a) and (b), C1 NARROWBAND and C2 at -5.0 fail.

## VERIFICATION GATE

```
# 1.  30 passed in 0.55s                                   (base: file absent; n = 30)
# 2.  414 passed, 1 skipped, 4 deselected in 35.10s        (base 384; 384 + 30 = 414; no failed/error)
# 3.  5 lines: 129 LEAN co2, 289 co, 290 co2, 291 o2, 293 lambda (O2_SENSOR_BIASED_HIGH)
# 4.  git status --porcelain after commit 0623e895: only this note and its .blocker.json (committed in the last commit)
```
Task-end gate:
- py_compile ok.
- `ruff check` All checks passed (rule_engine.py, the new test, test_rule_engine.py).
- `ruff --select S` rule_engine.py: All checks passed. The new test has 9 S101 (pytest `assert`); the neighbour `test_t_aud_575` has 10, the same idiom.
- pyright `0 errors, 0 warnings`.
- Deployed-layout import `from wired import diagnose`: ok.
- `audit/tools/isolation.py`: `violations: 0` (≤ 4).
- `baseline.sh`: NOT RUN. The task's Verification names only the gaslab suite. The change is gaslab-internal, and `classify`'s signature is unchanged.

## CODE REVIEW

- Every changed line maps to R1 (ontology, wiki), R2 with C1/C2 (`rule_engine.py`) or R3 (tests). No other line changed: `git show --stat 0623e895` lists 5 files, 147 insertions(+), 11 deletions(-).
- Anti-orphan: the new helper is read by `classify()`, and the tests exercise it through `classify`.
- Boundaries:
  - trim `None`: C1 rule.
  - `-5.0` exactly: not below the threshold, so O2 high is dropped (strict `<`, tested).
  - Empty candidate list: returned unchanged, and the `UNCLASSIFIED` path follows.
  - O2 high as the sole candidate with no trim: kept, so the box stays reachable (the reachability tests are green).
- Residual: `ranking.rank_candidates` / `classify_top3` take no trim and do not call the separator. The ranked differential keeps both hypotheses, by the plan's D2.

## Time (redispatch)

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + plan | 2026-12-15T21:11:01Z | 2026-12-15T21:20:34Z | 9.6 | ABSENT |
| redispatch: implement + verify + note | 2026-12-15T21:24:17Z | 2026-12-15T21:28:12Z | 3.9 | ABSENT |

Total 13.5 min against an expected 40 (stop rule 60). Context use is ABSENT: no meter is available in this session.
