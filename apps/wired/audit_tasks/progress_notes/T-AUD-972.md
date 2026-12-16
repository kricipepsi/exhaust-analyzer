# T-AUD-972 progress note

Task: `repo/apps/wired/audit_tasks/T-AUD-972_catalyst_failed_box_963_972(3).md` (plan: REQUIRED). Phase: plan stop.

## Baseline (First action, Preconditions, Verification 2-3 on BASE)

```
$ cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD
audit-T-AUD-fixes-20261211
09db1cd9
```
No `git status` line. BASE = `09db1cd9` (one commit after `f168d0b5`: `09db1cd9 audit: author T-AUD-972 ...`).

Preconditions: no `MISSING` line, then `1`.

Verification on BASE:
- Step 1: `no tests ran in 0.29s` (file absent).
- Step 2: `452 passed, 1 skipped, 4 deselected in 39.77s` (= P3).
- Step 3: no output, grep exit 1 (no `T-AUD-972` line yet).

## Readiness challenge

- (a) Starting state matches the task: clean tree, branch `audit-T-AUD-fixes-20261211`, BASE `09db1cd9`; P1 and P2
  match the ontology at lines 201-213 and 296-305; RULING_963 line 64 holds the quoted 963-Q13 band.
- (b) The new cases (a) fail for the intended reason on BASE: both ruling readings give `UNCLASSIFIED` with no
  candidate (CO 1.2 / 0.8 is above the old CO max 0.9 or the old lambda 0.995-1.005 / CO2 13.5 min excludes them;
  measured with an in-memory `classify` on BASE, see Evidence E3). The test file does not exist yet, so the
  pytest red run is owed at redispatch, before the R1 edit.
- (c) Independently derived decisive values: Brettschneider lambda of 200/1.2/13.6/0.9 = 0.9989 and of
  150/0.8/14.0/0.6 = 0.9987 (task says "about 0.998"); triangle sums 15.7 and 15.4 (valid 14-16). With R1 the
  collision audit returns 6 pairs, not 7: the CNLO/TIMING_RETARDED specificity ratio falls from 151.81/156.06 = 0.97 to
  156.06/430.14 = 0.36 (< 0.95). The pytest run of the R1 copy agrees (E1).
- (d) No hard contradiction. One SOFT finding: R2 says the collision audit "gains the pair"; it loses it (see
  `Assumptions worked past` and `T-AUD-972.blocker.json`). The plan resolves it.
- (e) Teach-back: widen `CATALYST_NOT_LIGHTING_OFF` to the 963-Q13 band so a warm-idle failed-catalyst reading on a
  car with a catalyst is that box, and resolve the two side effects without a new unresolved pair. The decisive check
  is the new test file ((a) green with R1, red without it) plus the gaslab suite at `466 passed, 1 skipped,
  4 deselected`.

## Assumptions worked past

1. SOFT (R2 (a), task line 57): "gains the pair ('CATALYST_NOT_LIGHTING_OFF', 'TIMING_RETARDED')". On the R1 copy the
   audit LOSES that pair: it is already in `gate_exposed_t_aud_934` (`test_validators.py:202`) at BASE, and R1 makes
   CNLO 2.8x wider, so the specificity gap now resolves the pair. Chosen interpretation: remove the entry from the
   expected set, as that set's own comment requires ("a resolved pair must leave this set"). Recorded in
   `T-AUD-972.blocker.json`.
2. "One case per R1 bound edge": R1 has five ranges, so ten edges (hc, co, co2, o2 min and max; lambda min and max).
   The unchanged edges (hc 75, co 0.5, o2 0.3) are included, because R1 restates them.
3. The guard `impl_guard` refused a Write under `C:/4DApp/recheck/` (not in Files to touch). Before that refusal, the
   simulation copy at `C:/4DApp/recheck/T-AUD-972/` (gaslab copy + `harness` copy, R1 by `sed`, probe edit by `sed`,
   probe scripts `diag.py`, `flips.py`, `edges*.py`, `probe.py`, `base.json`, `r1.json`) was written by Bash, as
   AGENTS.md § Environment allows for throwaway copies. After the refusal I made no further write there; the test
   readings were checked in memory with `python -c`. Cowork may delete that directory; nothing in the clone reads it.

## Evidence (simulation on the R1 copy, `C:/4DApp/recheck/T-AUD-972/labs/gaslab`)

- E1. R1 alone: `2 failed, 450 passed, 1 skipped, 4 deselected`. Failures:
  `test_each_hard_signature_appears[WORN_ENGINE-None]` ("WORN_ENGINE not reachable ... Seen: FLAT_CAMSHAFT,
  GDI_HPFP_INTERNAL_SEAL_LEAK, INCOMPLETE_COMBUSTION, UNCLASSIFIED, VACUUM_REGULATOR_DIAPHRAGM_RUPTURE,
  WORN_VALVE_SEALS") and `test_collision_audit_no_unresolved_overlaps` ("6 overlapping pairs ..." = the expected
  7 minus CNLO/TIMING_RETARDED).
- E2. R1 + probe move (below): `1 failed, 451 passed, 1 skipped, 4 deselected`; the one failure is the collision-audit
  expected-set entry. Removing it is the only remaining step (the 6 reported pairs equal the other 6 entries).
- E3. Cause of the probe failure (diag on BASE vs R1, `_candidate_rank`): the probe 260/0.15/14.0/0.30/65 matches
  WORN_ENGINE and WORN_VALVE_SEALS only (it does NOT match CNLO: CO 0.15 < 0.5). R1 widens the CNLO O2 width 0.4 -> 1.4,
  so the median O2 width in `rule_engine._typical_widths` rises 0.75 -> 1.2. That reorders the near-tie:
  WORN_ENGINE 4.99 vs WORN_VALVE_SEALS 5.00 (BASE) becomes 4.84 vs 4.75 (R1), so WORN_VALVE_SEALS wins.
- E4. Verdict flips, BASE vs R1, STABILIZED_IDLE, 71 280 grid readings (hc 11 x co 10 x co2 9 x o2 9 x nox 4,
  has_catalyst true and false, NON_GDI), script `flips.py`:
  - 894 cat `UNCLASSIFIED -> CATALYST_NOT_LIGHTING_OFF` (intended).
  - 252 cat `INCOMPLETE_COMBUSTION -> CATALYST_NOT_LIGHTING_OFF`: hc 200-400, co 0.6-2.0, co2 12.5-13.0, o2 0.4-1.7.
    Inside the 963-Q13 band (CO2 > 12 %), with a catalyst fitted. Taken as intended (the ruling's band).
  - 12 cat `EVAP_CANISTER_SATURATED -> CATALYST_NOT_LIGHTING_OFF`: a catch-all ranks last by design.
  - 120 cat + 120 no-cat `WORN_ENGINE -> WORN_VALVE_SEALS`: hc 120-260, co 0.2-0.4, co2 13.6-14.4, o2 0.05-0.2 (the
    E3 rank flip, independent of the catalyst).
  - No `has_catalyst false` reading becomes CNLO.
- E5. Boundary face: at CO exactly 0.5 with O2 <= 0.5, HC 75-100, NOx <= 50, CNLO still overlaps TIMING_RETARDED
  (and WORN_ENGINE / WORN_VALVE_SEALS at O2 <= 0.3). The narrower box now wins there (e.g. 80/0.5/13.6/0.3/50 ->
  TIMING_RETARDED); at BASE CNLO was the narrowest box. This is a measure-zero face (TIMING_RETARDED CO max 0.5 =
  CNLO CO min 0.5), and both bounds are cited.

## Plan

### Approach

One commit on `audit-T-AUD-fixes-20261211` with four edits, then the note and RESULT in a last commit.

1. **R1, `labs/gaslab/gaslab/data/gas_lab_ontology.yaml` lines 208-211 and 213.** hc max 125 -> 400, co max 0.9 -> 2.0,
   co2 13.5-14.5 -> 12.5-14.7, o2 max 0.7 -> 1.7, lambda 0.995-1.005 -> 0.98-1.02. Each line keeps its comment and
   appends `; T-AUD-972 (963-Q13)`. The hc line changes only its max but R1 restates the band, so it also carries the
   tag (Step 3 lists hc, co, co2, o2, lambda). nox (line 212) and the `dna_gate` stay unchanged.
2. **R2 (a), `labs/gaslab/tests/unit/test_validators.py:202`.** Delete `("CATALYST_NOT_LIGHTING_OFF",
   "TIMING_RETARDED"),` from `gate_exposed_t_aud_934`, and add one comment line above the set: `# T-AUD-972: R1 widened
   CATALYST_NOT_LIGHTING_OFF (963-Q13); the specificity gap (ratio 0.36 < 0.95) resolves its TIMING_RETARDED pair.`
   - Why it happens: R1 raises the CNLO raw width from 151.81 to 430.14; TIMING_RETARDED is 156.06; the ratio
     0.97 -> 0.36 falls below the audit's 0.95 line. The bounds still touch at CO = 0.5 (E5).
   - Resolution named: the audit's existing specificity rule. At run time `_candidate_rank` picks the narrower
     TIMING_RETARDED on the shared face (E5). No `REASONING_RESOLVED` entry: no grammar rule decides this pair, and
     the pair is no longer reported, so R4 ("a pair it newly reports") does not apply. No assertion is loosened: the
     set stays exact, and the test still fails on any new pair.
3. **R2 (b), `labs/gaslab/tests/fixtures/synthetic_grid.py:63-66`.** Move the WORN_ENGINE probe from
   `hc=260, co=0.15, co2=14.0, o2=0.30, nox=65` to `hc=260, co=0.6, co2=14.0, o2=0.25, nox=65`, and rewrite its comment:
   CO 0.6 is the GAS_WIKI §7.16 "slight increase" (the reading of `test_worn_engine_generalised_wear`,
   `test_rule_engine.py:336-347`); it escapes WORN_VALVE_SEALS (GAS_WIKI §7.21 CO low, max 0.5) and CNLO (O2 0.25 < 0.3).
   The old comment ("lambda ≈ 0.972") is wrong: the old probe's lambda is 0.9995; the new one is 0.9836, inside
   WORN_ENGINE 0.97-1.03.
   - Why it happens: E3 (rank flip through the median O2 width, not a CNLO match).
   - Measured: the new probe matches WORN_ENGINE (and GDI_INTAKE_VALVE_CARBON on the GDI view, rank 108) on BASE and on
     R1, and classifies WORN_ENGINE in all three DNA views, on both. It no longer depends on a 0.01 rank tie.
4. **R3, NEW `labs/gaslab/tests/unit/test_t_aud_972_catalyst_failed_box.py`.** `STABILIZED_IDLE`, the `_dna()` of
   `test_t_aud_575_leak_dilution_co.py` (PORT, Euro 4, WIDEBAND, NA) with a `has_catalyst` parameter. 14 cases:
   - (a) x2: 200/1.2/13.6/0.9/50 and 150/0.8/14.0/0.6/50, has_catalyst true -> `(CATALYST_NOT_LIGHTING_OFF, VALID)`.
   - (b) x2: the same readings, has_catalyst false -> not `CATALYST_NOT_LIGHTING_OFF` (measured: `UNCLASSIFIED`).
   - 8 gas-edge cases: the edge value is read from the loaded ontology, the other gases are fixed companions:
     hc min {co 0.6, co2 13.0, o2 0.4}; hc max {co 0.6, co2 13.6, o2 0.6}; co min {hc 100, co2 13.6, o2 0.6};
     co max {hc 100, co2 13.0, o2 1.2}; co2 min {hc 100, co 1.0, o2 0.6}; co2 max {hc 100, co 0.6, o2 0.6};
     o2 min {hc 80, co 0.6, co2 14.5}; o2 max {hc 150, co 2.0, co2 13.0}; nox 50 in all. Each asserts
     `(CATALYST_NOT_LIGHTING_OFF, VALID)`.
   - 2 lambda-edge cases (lambda is computed, not an input): 100/1.4/13.6/0.6/50 (lambda 0.9829) and
     100/0.6/13.0/0.8/50 (lambda 1.0176). Each asserts the computed lambda lies within 0.005 inside the loaded bound,
     then `(CATALYST_NOT_LIGHTING_OFF, VALID)`.
   - All 14 measured in memory on the R1 copy (PORT DNA): every assertion holds.
   - Mutant "revert R1": the red run is the mutant. At redispatch I write the test file first and run Step 1 on
     the BASE ontology (cases (a) must fail; I record the lines), then apply R1 and run again. No stash or hand copy.
5. No `rule_engine.py` edit.

### Choices the task leaves open

| choice | taken | rejected | why |
|---|---|---|---|
| R2 (a) resolution | remove the pair from `gate_exposed_t_aud_934` | a `differentiator_edges` entry or a gate | the audit no longer reports the pair; an edge would need a physical separator with a source, and neither box has one (both STABILIZED_IDLE, TIMING_RETARDED has no DNA gate) |
| R2 (a) | — | a `REASONING_RESOLVED` entry | no grammar rule decides this pair; the set is for pairs the audit reports |
| R2 (b) resolution | move the probe input (CO 0.15 -> 0.6, O2 0.30 -> 0.25), wiki §7.16 | a WORN_ENGINE/WORN_VALVE_SEALS edge | no edge type separates two STABILIZED_IDLE boxes with no DNA difference; `rpm_differential` filters by state only |
| R2 (b) | — | a bound edge on WORN_ENGINE or WORN_VALVE_SEALS | no cited source; R2 forbids it |
| R2 (b) | — | a `rule_engine.py` change (freeze or exclude the median widths) | not one of the enumerated approaches (header: bounded judgement); named here as a dead end Cowork can open as a row |
| edge-case count | 10 edges (hc/co/co2/o2 min+max, lambda min+max) | only the 7 changed edges | R1 restates all five ranges |

### Decision for Cowork (behaviour change the probe move does not undo)

E4: 240 grid readings in the WORN_ENGINE ∩ WORN_VALVE_SEALS overlap (hc 120-260, co 0.2-0.4, o2 <= 0.2) change their
idle-only verdict from WORN_ENGINE to WORN_VALVE_SEALS, on cars with and without a catalyst. The cause is the
median-width ranking (E3), not CNLO matching. `test_rule_engine.py:394` says "Idle-only verdict is WORN_ENGINE" for
one such reading (258/0.13/14.4/0.26/9), but that test passes `reading_high`, so no test asserts the idle-only verdict
and the suite stays green. The plan accepts this flip, because the task enumerates no approach that keeps it (a fix is
a `rule_engine.py` ranking change). If Cowork wants the old order kept, that is a separate ranking row, or an approval
in `corrections/` to edit `_typical_widths` here.

### Tests whose expectation changes

- `tests/unit/test_validators.py::test_collision_audit_no_unresolved_overlaps`: expected set 7 -> 6 (reason above).
- `tests/fixtures/test_synthetic_grid_probes.py::test_each_hard_signature_appears[WORN_ENGINE-None]`: unchanged
  assertion; its input fixture moves (`synthetic_grid.py`).
- No other existing test changes. Simulated suite (R1 + probe move, E2): `1 failed, 451 passed`; with the set edit,
  predicted `452 passed`; with the 14 new cases, `466 passed, 1 skipped, 4 deselected`.

### Gate populations (the plan adds no rule or gate in production code)

- New test file: checked on 14 readings in memory on the R1 copy; it runs over the same 14 cases
  (`pytest tests/unit/test_t_aud_972_catalyst_failed_box.py`). False pass: an edge case won by CNLO only because a
  narrower box is absent; each companion was chosen so the candidate list is CNLO alone or CNLO + a DNA-gated box
  (co-min: EGR_STUCK_OPEN, removed by `egr_equipped=False`). False fail: a later ontology edit that widens a
  competing box onto a companion point; the failure message names the verdict.
- Collision-audit set edit: checked on the full ontology (E1); runs over every fault pair. False pass: the shared
  face at CO = 0.5 (E5) is resolved only by rank, not by a physical separator. False fail: none known.
- Order dependency: R1 changes the median widths used by `_candidate_rank` for every fault (E3); every later step
  runs against the R1 ontology, so the probe and edge readings were measured with R1 in place.

### Commands at redispatch (and the paths they write)

1. `git -C C:/4DApp/repo status --porcelain; git -C C:/4DApp/repo rev-parse --short HEAD` (no write).
2. Create the test file (writes `labs/gaslab/tests/unit/test_t_aud_972_catalyst_failed_box.py`); run Verification
   Step 1 on the BASE ontology: expect both (a) cases to fail; record each failure line.
3. Edit the ontology (R1), `test_validators.py`, `synthetic_grid.py`.
4. Verification Steps 1-4 (no writes; `PYTHONDONTWRITEBYTECODE=1`, `-p no:cacheprovider`). Expect Step 1
   `14 passed`; Step 2 `466 passed, 1 skipped, 4 deselected`.
5. Task-end gate: `py_compile`, `py -m ruff check`, `ruff --select S`, pyright on the three `.py` files; import sanity.
6. `git add <4 paths>` then `git -c user.name=Claude -c user.email=noreply@anthropic.com commit -m "fix(T-AUD-972): ..." -- <4 paths>`;
   then the note and RESULT in a last commit.

PLAN READY

## Redispatch (plan APPROVED, correction 1)

- Start 2026-12-16T00:22:21Z. HEAD `272b068a` (Cowork's approval commits on top of `09db1cd9`); tree held only this
  note and its `.blocker.json`. `corrections/T-AUD-972_plan_correction_1.md` has no `### Plan-time digest ###` table,
  so there was no digest to recompute.
- Correction C1 applied: case 15 `test_signature_is_the_963_q13_band` asserts the loaded bounds as literals.
- Red run (test file written, ontology still BASE): `13 failed, 2 passed in 0.52s`. Both (a) cases fail with
  `- CATALYST_NOT_LIGHTING_OFF` / `+ UNCLASSIFIED`; the literal case, the 8 gas-edge and 2 lambda-edge cases fail; the
  2 (b) cases pass (they also hold on BASE, as expected for a negative case). This red run is the "revert R1" mutant.
- One deviation from the plan text: pyright reported `Argument of type "float" cannot be assigned to parameter
  "has_catalyst"` for `_classify(ontology, **gases)`. `_classify` now takes `gases` as a positional dict. No case
  changed.

## VERIFICATION GATE

| step | expected | got |
|---|---|---|
| 1 | `15 passed` (correction 1) | `15 passed in 0.41s` |
| 2 | `467 passed, 1 skipped, 4 deselected` | `467 passed, 1 skipped, 4 deselected in 36.17s` |
| 3 | R1 lines hc, co, co2, o2, lambda | lines 208, 209, 210, 211, 213 |
| 4 | nothing for this row's files after its commits | after commit `2d243a98`: only this note, the `.blocker.json` and the RESULT (committed last) |

Previous decisive failures absent: `test_each_hard_signature_appears[WORN_ENGINE-None]` and
`test_collision_audit_no_unresolved_overlaps` pass inside step 2's 467.

Task-end gate (skill):
1. Compile (ast parse) OK; `py -m ruff check` on the 3 `.py` files: `All checks passed!`. `ruff --select S`: S101
   (`assert`) only. 7 are in the new pytest file; `test_validators.py` has 23, the same 23 as at `272b068a`. No other
   S rule fires.
2. pyright 1.1.410: `0 errors, 0 warnings, 0 informations`.
3. Import sanity: `from wired import diagnose` -> `import ok`.
4. Scoped tests: steps 1-2.
5. `bash audit/tools/baseline.sh`: comlab 1293 passed / 5 skipped; dnalab 27; dtclab 618; gaslab 467 / 1 / 4 deselected;
   obdlab 667; symptomlab 72; vinlab 448 / 8; apps/wired 322; apps/ui 169. All suites pass. Exit 1 comes from the
   isolation section: `violations: 1`
   (`labs\comlab\registry\tests\test_t_aud_775_d8.py:5 comlab -> dtclab.schemas.vocabulary`), a file this row did not
   touch; the skill's limit is 4 or fewer.
6. Acceptance: the 15 new cases are green; the 13 red cases were red on BASE.
7. Isolation: `violations: 1` (<= 4).
8. Anti-orphan: no new production name (YAML values and test code only).
9. Diff review: done (`git diff` before commit). Every line traces to R1, R2 (a), R2 (b) or R3.
10. `git status --porcelain`: see step 4.

## CODE REVIEW

- Scope: 4 code paths, all in Files to touch (`gas_lab_ontology.yaml` R1 lines; `tests/unit/test_validators.py` and
  `tests/fixtures/synthetic_grid.py` as the approved plan names; the NEW test file). No `rule_engine.py` edit. Out of
  scope held: no `CATALYST_OVERWHELMED`, post-cat routing or wiki change.
- Provenance: every changed YAML line keeps its comment and appends `; T-AUD-972 (963-Q13)`. The probe values carry
  the GAS_WIKI §7.16 / §7.21 reason.
- Assertions: the collision set stays an exact match; one entry removed, with its reason in a comment. No assertion was
  weakened.
- Known behaviour changes (accepted in correction 1, owned by T-AUD-987): the idle-only WORN_ENGINE -> WORN_VALVE_SEALS
  flip (E4), and the CO 0.50 / O2 0.30 edge faces going to narrower boxes by rank (E5).
- Findings: none open.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + plan | 2026-12-16T00:07:44Z | 2026-12-16T00:16:23Z | 8 | ABSENT (no context meter in this session) |
| implement + verify (redispatch) | 2026-12-16T00:22:21Z | 2026-12-16T00:29:36Z | 7 | ABSENT (no context meter in this session) |
