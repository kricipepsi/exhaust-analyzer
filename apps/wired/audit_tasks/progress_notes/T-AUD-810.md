# T-AUD-810 progress note

Task: `apps/wired/audit_tasks/T-AUD-810_logic_fix_overwhelmed_variable_lambda_810(2).md` (plan: REQUIRED).
Phase: plan stop. No source or test file is edited.

## Baseline

First action (`cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD`),
2026-12-14T23:07:42Z:
- branch `audit-T-AUD-fixes-20261211`; `BASE = d7f02e3b`.
- `git status` lines: only files of the parallel rows T-AUD-814 and T-AUD-825 (comlab, apps/wired tests, their notes).
- During the precheck those rows committed: HEAD is now `e99e51d4` (`f67fe314` T-AUD-825, `e99e51d4` T-AUD-814).
  Both commits touch only comlab and apps/wired tests; `labs/gaslab` is unchanged between `d7f02e3b` and `e99e51d4`.

Preconditions: `checked`, no `MISSING` line.

Verification on the base (run at HEAD `e99e51d4`):
```
1. REPRO D8 idle=CATALYST_OVERWHELMED(1.000) dual=EVAP_CANISTER_SATURATED(0.951) vs CATALYST_OVERWHELMED at both
2. 348 passed, 1 skipped, 4 deselected in 31.17s
3. 282 passed in 49.43s
4. ?? apps/wired/audit_tasks/progress_notes/T-AUD-814.blocker.json
   ?? apps/wired/audit_tasks/progress_notes/T-AUD-814.md
   ?? apps/wired/audit_tasks/progress_notes/T-AUD-825.md
```
Step 1 matches. Step 3 matches. Step 2 differs: 348, not 345 (see Assumptions worked past, finding 1).

## Readiness challenge

- (a) Starting state: branch matches; Rule 7.6 joint removal is at `labs/gaslab/gaslab/resolution.py:506-508`;
  probe prints REPRO D8. The gaslab count is 348, not 345 (soft, finding 1). HEAD moved by parallel rows (soft, finding 2).
- (b) The red test is R3(a). On BASE the λ of the probe reading is 0.915 (probe docstring), so line 506 is true and
  line 508 drops `CATALYST_OVERWHELMED`; R3(a) fails on `assert "CATALYST_OVERWHELMED" in survivors`.
- (c) Independent value: with the planned change applied in memory (dry run below), the probe prints `NOREPRO D8`
  (exit 1). This equals the expected after-state of Verification step 1.
- (d) No contradiction prevents implementation. Criterion 2 ("each NEW test fails on BASE") cannot hold for R3(b) and
  R3(c), which are guards of behaviour BASE already has (soft, finding 3).
- (e) Teach-back: Rule 7.6's fuel-control precondition removes only `CATALYST_NOT_LIGHTING_OFF`; out of the λ window,
  `CATALYST_OVERWHELMED` survives only when the 2500 RPM reading also meets the OVERWHELMED gas vector (raw readings
  at both speeds). The decisive check is the D8 probe changing from REPRO to NOREPRO, with R3(a) red on BASE and green
  after, and the mutant (restored joint removal) turning R3(a) red again.

## Assumptions worked past

1. Gaslab base count is 348, not 345. `git log --oneline -15 -- labs/gaslab/tests` shows `aecc216a fix(T-AUD-803)`
   adding `test_t_aud_673_d1_vvt_dtc_gated.py` after the task was written. I use the measured 348 as the base count;
   the after count is expected to be 348 + 3 = 351.
2. HEAD moved from `d7f02e3b` to `e99e51d4` during the precheck (parallel rows T-AUD-825 and T-AUD-814 committed).
   `git diff d7f02e3b --stat` would list their paths, so criterion 3 would fail for reasons outside this row. I will
   record `BASE` again as the HEAD at the start of the redispatch, and check criterion 3 with
   `git diff $BASE --stat` against that sha (and also show `git diff d7f02e3b --stat -- labs/gaslab apps/wired/audit_tasks/progress_notes/T-AUD-810.md apps/wired/audit_tasks/results`).
3. Criterion 2 against R3(b) and R3(c): only R3(a) can fail on BASE. R3(b) and R3(c) are guards. Each has its own
   mutant instead: R3(b) fails if the precondition no longer removes `CATALYST_NOT_LIGHTING_OFF`; R3(c) fails if
   `CATALYST_OVERWHELMED` is kept with no test (the naive fix). I record their BASE result as PASS (expected) and run
   both mutants.

These three are in `progress_notes/T-AUD-810.blocker.json` (soft, `stopped: false`).

## The R2 decision (wiki)

`labs/gaslab/wiki/05_fault_atlas_part_a.md:84` (GASWIKI-05, `FAULT_CATALYST_OVERWHELMED`):
> **gas_vector:** HC > 200 ppm | CO > 1.0 % | CO₂ < 12 % | O₂ variable | NOₓ > 500 ppm | λ variable

`labs/gaslab/wiki/07_catalyst_postcat_logic.md:85` (GASWIKI-07 §7.6 routing):
> raw readings at both speeds with engine-out pollution beyond cat capacity ⇒ `CATALYST_OVERWHELMED`

`labs/gaslab/wiki/07_catalyst_postcat_logic.md:74` (§7.6 step 1) puts the λ precondition on the weak-vs-dead converter
test ("A cat cannot process bad feed gas"). OVERWHELMED is the bad-feed-gas case, so the precondition does not apply to it.

The wiki gives bands for rich fuelling: the OVERWHELMED vector itself, with O₂ and λ free. So the test is:
**out of the λ window, keep `CATALYST_OVERWHELMED` only when `reading_high` also meets the OVERWHELMED vector on HC,
CO, CO₂ and NOₓ** (no delta between the speeds). O₂ and λ are not tested ("variable"). The probe's high reading
(HC 400, CO 3.0, CO₂ 11.0, NOₓ 700, O₂ 0.5) meets it; that it fails `high_is_dead` (`o2 > 0.5`) does not matter on
this path. No new number: the bands are read from the ontology entry that classified the idle reading,
`labs/gaslab/gaslab/data/gas_lab_ontology.yaml:215-226` (`hc min 200`, `co min 1.0`, `co2 max 12.0`, `nox min 500`,
each cited `GAS_WIKI §7.10`).

## Plan

### Approach

Edit only the `if not (0.98 <= lchem <= 1.02 ...)` branch of Rule 7.6 (`resolution.py:506-508`). The `else` branch
(λ in window, weak-vs-dead routing) is unchanged; the dead-at-both-speeds routing is T-AUD-809.

```python
        if not (0.98 <= lchem <= 1.02 and 0.98 <= lchem_high <= 1.02):  # wiki: GAS_WIKI §7.6
            # Fuel control is bad: the weak-catalyst check does not apply (GASWIKI-07 §7.6 step 1).
            # OVERWHELMED has variable lambda (GASWIKI-05); it stays only when the high-idle
            # reading is also raw engine-out on its ontology bands (no delta, GASWIKI-07 §7.6 routing).
            overwhelmed_sig = faults["CATALYST_OVERWHELMED"]["signature"]
            high_is_overwhelmed = all(
                _value_within_bounds(getattr(reading_high, gas), overwhelmed_sig[gas])
                for gas in ("hc", "co", "co2", "nox")
            )
            survivors = [
                c for c in survivors
                if c != "CATALYST_NOT_LIGHTING_OFF"
                and (c != "CATALYST_OVERWHELMED" or high_is_overwhelmed)
            ]
```
`faults = ontology["faults"]` is already bound at the top of `apply_differentiators` (`resolution.py:282`).
`_value_within_bounds` is the module's existing helper (`resolution.py:86`). No signature, return type or exception
changes: `apply_differentiators(...) -> list[str]`. A `KeyError` would rise only if the ontology lost the
`CATALYST_OVERWHELMED` entry; `test_ontology.py` already guards that entry.

### Choices the task leaves open

- Where the bands come from. Taken: read the ontology `CATALYST_OVERWHELMED.signature`. Rejected: literals
  `200 / 1.0 / 12.0 / 500` with `# wiki:` comments, the style of the neighbouring lines. Why: R2 says "no new number";
  the ontology entry is the same source that classified the idle reading, so idle and 2500 use one band set.
- Bounds are inclusive (`>= 200`, `<= 12.0`), as `_value_within_bounds` and the idle classification already apply
  them. The wiki writes `>` and `<`. Rejected: strict bounds, which would make the two speeds disagree at the edge.
- O₂ and λ are not tested on `reading_high`. Why: the wiki writes "variable" for both.
- The `else` branch is not touched, though OVERWHELMED in window still needs `has_dead_both`. Why: T-AUD-809 owns it.

### Tests (NEW `labs/gaslab/tests/unit/test_t_aud_673_d8_overwhelmed_variable_lambda.py`)

Each calls `apply_differentiators([...], reading, dna, load_ontology(), engine_state=STABILIZED_IDLE, reading_high=...)`
with the probe's DNA (`has_catalyst=True`, EURO_4, port injection) and asserts membership only (later route appends
are not this row's).
- (a) idle and high = probe reading `GasReading(hc=400, co=3.0, co2=11.0, o2=0.5, nox=700)`; candidates
  `["CATALYST_OVERWHELMED"]` ⇒ `CATALYST_OVERWHELMED` in result. BASE: FAIL (line 508 removes it).
- (b) same readings, candidates `["CATALYST_NOT_LIGHTING_OFF", "CATALYST_OVERWHELMED"]` ⇒ `CATALYST_NOT_LIGHTING_OFF`
  not in result; a precondition assert that `lambda_chem` of the reading is outside [0.98, 1.02]. BASE: PASS (guard).
- (c) idle = probe reading, high = `GasReading(hc=150, co=3.0, co2=11.0, o2=0.5, nox=700)` (HC under the vector's
  200, still rich so λ stays out of window, asserted) ⇒ `CATALYST_OVERWHELMED` not in result. BASE: PASS (guard).

### Commands and the paths they write

1. Re-record `BASE` (`git rev-parse --short HEAD`); write the test file; run it on BASE:
   `cd labs/gaslab && PYTHONDONTWRITEBYTECODE=1 $PY -m pytest -p no:cacheprovider -q tests/unit/test_t_aud_673_d8_overwhelmed_variable_lambda.py`
   expect `1 failed, 2 passed`, the failure on (a). Writes nothing else.
2. Edit `resolution.py` as above; rerun the file: `3 passed`.
3. Mutants (edits in the working tree, each reverted with `git diff` checked empty for the hunk):
   M1 restore the joint removal ⇒ (a) fails; M2 keep OVERWHELMED unconditionally ⇒ (c) fails;
   M3 drop `CATALYST_NOT_LIGHTING_OFF` from the removal ⇒ (b) fails.
4. Inner loop and task-end gate: `py_compile`, `py -m ruff check`, `py -m ruff check --select S`,
   `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on both `.py` files; import sanity;
   `audit/tools/isolation.py`.
5. Verification steps 1-4 as written. Expected: `NOREPRO D8`; `351 passed, 1 skipped, 4 deselected`; `282 passed`.
6. Commit 1 (`resolution.py`, test file), commit 2 (note, RESULT), each by explicit path on
   `audit-T-AUD-fixes-20261211`.

### Gate population (the one rule this plan adds)

- Rule: out of the λ window, OVERWHELMED survives iff `reading_high` meets the OVERWHELMED vector on HC/CO/CO₂/NOₓ.
- Checked on: the D8 probe pair (dry run below) and the three R3 cases.
- Runs over: every `apply_differentiators` call with `has_catalyst`, `reading_high` given, λ out of window and
  `CATALYST_OVERWHELMED` among the candidates; population measured by the whole gaslab suite (`348` base tests,
  Verification step 2) and the wired suite (`282`, step 3), which carries the dual-reading UI paths.
- False pass: a 2500 reading that meets the vector because the probe sat in a rich puddle while the engine is
  otherwise fine; GASLab has no flow/temperature input to tell, and COMLab escalation is the wiki's answer.
- False fail: an overwhelmed engine whose 2500 reading falls just under a band (for example HC 190 when CO is 3 %);
  OVERWHELMED is dropped and another candidate wins, which is BASE's behaviour for that reading.
- Order effect: the change widens the survivor list before `_append_rpm_routes`; no later step in Rule 7.6 runs
  after this branch, so the `else` routing is not affected.

### Dry run (no repo write)

`C:/4DApp/recheck/T-AUD-810/try_plan.py` patches the block in memory and runs the probe:
```
cd C:/4DApp/repo && PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe -X utf8 -B C:/4DApp/recheck/T-AUD-810/try_plan.py 2>&1 | tail -3
NOREPRO D8
probe exit 1
```

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + plan | 2026-12-14T23:07:42Z | 2026-12-14T23:11:49Z | 4 | ABSENT |
| redispatch: implement + verify | 2026-12-14T23:13:41Z | 2026-12-14T23:19:05Z | 5 | ABSENT |

Note for the redispatch: at the plan stop a parallel row (probably T-AUD-805, whose note is untracked beside this one) has uncommitted edits in `labs/gaslab/gaslab/rule_engine.py` and a NEW `labs/gaslab/tests/unit/test_t_aud_673_d3_specificity_normalised.py`. The gaslab base count will move again; re-measure it at redispatch.

Stopped for plan review. Redispatch implements from `corrections/`.

## Redispatch (plan APPROVED, `corrections/T-AUD-810_plan_correction_1.md`)

The correction has no `### Plan-time digest ###` table, so there are no digests to recompute.

Baseline again (2026-12-14T23:13:41Z): branch `audit-T-AUD-fixes-20261211`; `BASE = 8f1fd7f7`.
`git diff d7f02e3b 8f1fd7f7 --stat -- labs/gaslab` is empty. The T-AUD-805 gaslab edits are gone (T-AUD-805 was
closed without acceptance). Gaslab on BASE: `348 passed, 1 skipped, 4 deselected in 25.93s`.

Red gate on BASE (NEW test file only, before the code edit):
```
E       AssertionError: assert 'CATALYST_OVERWHELMED' in []
FAILED tests/unit/test_t_aud_673_d8_overwhelmed_variable_lambda.py::test_d8_dual_overwhelmed_reading_keeps_overwhelmed
1 failed, 2 passed in 1.23s
```
R3(a) fails because line 508 removes OVERWHELMED. R3(b) and R3(c) pass on BASE, as guards (soft finding 3).

After the edit: `3 passed in 0.66s`.

Mutants (applied in memory by `C:/4DApp/recheck/T-AUD-810/mutants.py`, so the tree is not written):
```
M1 joint removal | dual_overwhelmed_readi=FAIL off_window_still_remov=pass high_reading_off_overw=pass
M2 keep OVERWHELMED always | dual_overwhelmed_readi=pass off_window_still_remov=pass high_reading_off_overw=FAIL
M3 keep NOT_LIGHTING_OFF | dual_overwhelmed_readi=pass off_window_still_remov=FAIL high_reading_off_overw=pass
```

## VERIFICATION GATE

```
1. NOREPRO D8
2. 351 passed, 1 skipped, 4 deselected in 19.55s
3. first run: 1 failed, 281 passed in 41.24s ; rerun: 284 passed in 44.39s
4. (after commit 1) only this row's note and blocker records, and the parallel T-AUD-817 files
```
- Step 1: the expected after-state. Before the fix it was `REPRO D8 ...`.
- Step 2: 348 + 3 NEW = 351, with no `failed` or `error`.
- Step 3: the first after-run failure was `test_p030x_pattern_matches_the_wiki[P0310-False]`. That is the wired pin
  that T-AUD-822 (`8f1fd7f7`) broke and Cowork fixed in `e4c6589c` during this run. The pre-fix pin still fails
  against the current tree, and it does not import gaslab. The rerun, with this row's change, prints `284 passed`
  (282 plus the cases the fix added). Soft finding, in `T-AUD-810.blocker.02.json`.
- Other gates: `py_compile` passes. `ruff check` on both files: `All checks passed!`. `ruff --select S`:
  `resolution.py` is clean; the test file has 7 S101 (pytest `assert`), and the neighbour
  `test_t_aud_673_d5_invalid_reading_high.py` has 22 of the same kind. pyright: `0 errors, 0 warnings, 0 informations`.
  Import sanity: `import ok`. `audit/tools/isolation.py`: `violations: 0`.
  `bash audit/tools/baseline.sh`: NOT RUN. The task's Verification does not name it; the gaslab and wired suites it
  covers were run above.

## CODE REVIEW

- Scope: the diff in `15b5acbc` is the Rule 7.6 out-of-window branch (`resolution.py`) and the NEW test file. The
  `else` branch (T-AUD-809), Rule 8.9 and the probes are not touched.
- Contracts: no new field, key, enum value or function. `overwhelmed_sig` and `high_is_overwhelmed` are locals, read
  on the next lines (anti-orphan holds).
- Provenance: no new numeric literal. The bands come from the ontology `CATALYST_OVERWHELMED.signature`, which cites
  `GAS_WIKI §7.10` on each band. The comments cite GASWIKI-05 and GASWIKI-07 §7.6.
- Boundaries: no cross-lab import. The test imports only `gaslab`.
- Tests: no network, deterministic, membership asserts only.
- Verdict: CLEAN-WITH-FINDINGS. Every in-scope gate passed. Step 3 needed a rerun for a named, pre-existing cause
  (T-AUD-822 pin, fixed in `e4c6589c`).
