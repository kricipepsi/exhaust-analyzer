# T-AUD-982 progress note — EGR_STUCK_OPEN co 0-2.5 behind a normalising high-idle gate

## Baseline (First action, 2026-12-16T20:45:58Z)

```
$ cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD
audit-T-AUD-fixes-20261211
dcaf90f8
```
No `git status` line. `BASE = dcaf90f8`. P5 names `f629c782`: it is an ancestor of `dcaf90f8`
(`git merge-base --is-ancestor f629c782 HEAD` → ANCESTOR), and `git diff --stat f629c782..HEAD` touches only 4
`apps/wired/audit_tasks/` docs, so the gaslab code is the same as P5.

Preconditions: no `MISSING` line, `1`, no `EXISTS` line. P1-P4, P6 found where the task says
(EGR_STUCK_OPEN at ontology line 499, co at line 507; wiki lines 71-72; `_deposit_misfire_cleared` at
`resolution.py:142`, step 1b at :331-332; test_ontology.py:224; test_validators.py:212; `reading_high` at
rule_engine.py:333/358/602).

Verification on BASE:
```
1. no tests ran in 0.28s                                   (file absent)
2. 583 passed, 1 skipped, 4 deselected in 35.09s
3. 322 passed in 31.97s
4. labs/gaslab/gaslab/resolution.py:0
   labs/gaslab/gaslab/data/gas_lab_ontology.yaml:0
5. (empty)
```

## Readiness challenge

- (a) Starting state matches: clean tree, branch `audit-T-AUD-fixes-20261211`, BASE `dcaf90f8`, P5 counts reproduced.
- (b) The test fails for the intended reason: in-memory simulation on BASE (`C:/4DApp/recheck/scratch/t982/sim.py`)
  gives a → INCOMPLETE_OXIDATION and k → UNCLASSIFIED (EGR_STUCK_OPEN expected), because co 1.2 / 0.8 is above the
  base EGR co max 0.5. The red run of the new file on BASE code is step 1 of the implementation.
- (c) Independent expected values: the same simulation with R1+R2 (+R4 option B) gives a EGR/EGR, b POA/INC_OX,
  c-h INCOMPLETE_OXIDATION, i EGR, j RICH_MISFIRE/RICH_MISFIRE, k EGR/EGR (classify/rank top). Every base value
  equals the R6 table's base column; every after value meets the R6 expected column.
- (d) No contradiction blocks the work. R5 resolves with no new `REASONING_RESOLVED` entry (see Plan § R5).
- (e) Teach-back: EGR_STUCK_OPEN takes co 0.0-2.5, but its candidate survives co above 0.5 only with a VALID,
  normalising 2500 RPM reading, and gives way to RICH_MISFIRE when HC is above `rich_ndir_hc_min`. The decisive
  check is the new 11-case file: a and k fail on BASE and pass after, b-h stay off EGR, j stays RICH_MISFIRE on both
  paths, and the gaslab suite goes to 583 + n passed.

## Assumptions worked past

- P5 cites base `f629c782`; HEAD is `dcaf90f8` (docs-only commit on top). I treat `dcaf90f8` as `BASE`.
- R5 says "each pair that R1 newly reports is resolved in the ontology or named in `REASONING_RESOLVED`". The one new
  pair (below) is resolved by the audit's own specificity-gap path (ratio 0.0105 < 0.95), so it never reaches
  `truly_unresolved`. I add no `REASONING_RESOLVED` entry for it, and record it here.

## Plan

### Approach

1. **R1/R2 ontology** (EGR_STUCK_OPEN entry only, `gas_lab_ontology.yaml:499-511`):
   - `co:  { min: 0.0, max: 2.5 }    # GASWIKI-06B §FAULT_EGR_STUCK_OPEN — idle CO 0.0–2.5 % (963-Q18); T-AUD-982`
   - `normalises_at_2500_rpm: true   # GASWIKI-06B §FAULT_EGR_STUCK_OPEN — under load HC normalises, CO normal (963-Q18); T-AUD-982`
   - `ungated_co_max: 0.5            # T-AUD-534 W1653: idle-only CO ceiling; above it a normalising 2500 RPM reading is needed (T-AUD-982)`
2. **R2/R3 helper** in `resolution.py`, beside `_deposit_misfire_cleared`:
   ```python
   def _egr_co_band_normalised(entry: dict, reading: GasReading, reading_high: GasReading | None, ontology: dict) -> bool
   ```
   Returns True when the entry has no `normalises_at_2500_rpm` / `ungated_co_max`, or `reading.co <= ungated_co_max`.
   Else returns False when `reading_high is None` or `sample_validity(reading_high) == SampleValidity.INVALID`; else
   True only when `lambda_chem(reading_high)` is inside NORMAL_OPERATION's `signature.lambda`, `reading_high.hc <
   reading.hc` and `reading_high.co < reading.co`. Raises nothing new (the NORMAL_OPERATION lookup indexes as the
   GDI helper does). Called in `apply_differentiators` step 1b, directly after the `_deposit_misfire_cleared` call:
   `if not _egr_co_band_normalised(entry, reading, reading_high, ontology): continue`. The GDI helper is not changed.
3. **R4 mechanism** — option B, pairwise co-survival, in `resolution.py`:
   ```python
   def _resolve_egr_rich_misfire_cosurvival(survivors: list[str], reading: GasReading, ontology: dict) -> list[str]
   ```
   When both `EGR_STUCK_OPEN` and `RICH_MISFIRE` survive, `reading.co > EGR_STUCK_OPEN.ungated_co_max` and
   `reading.hc > reasoning_grammar.collision_rule.rich_ndir_hc_min` (read from the ontology; no new literal), drop
   `EGR_STUCK_OPEN`. Called in `apply_differentiators` right after the survivor loop (before the LEAN/timing blocks),
   so both `classify()` and `rank_candidates()` (via `rule_engine._resolve_candidates`) get it. No `rule_engine.py`
   or `ranking.py` edit.
4. **Tests**: re-pin `test_t_aud_534_egr_stuck_open_co` to `{"min": 0.0, "max": 2.5}` with the reason
   `# 963-Q18: GASWIKI-06B idle CO 0.0–2.5 % (T-AUD-982)`; update the P4 comment on the
   `("EGR_STUCK_OPEN", "RICH_MISFIRE")` entry (pair stays in the set, see § R5). NEW
   `tests/unit/test_t_aud_982_egr_co_gate.py`: one parametrised test over cases a-k (11 ids; asserts the classify
   result, and for a, j, k that `rank_candidates(...)[0].signature` equals it) plus `test_case_g_premise`
   (`sample_validity(reading_high) == INVALID`) → **n = 12**. Case g's parametrised row also asserts the premise first.

### Choices the task leaves open

| choice | taken | rejected | why |
|---|---|---|---|
| R4 mechanism | B: pairwise drop of EGR when RICH_MISFIRE also survives, co > `ungated_co_max`, HC > `rich_ndir_hc_min` | A: in the R2 helper, drop EGR's gated band whenever HC > `rich_ndir_hc_min` | Both pass a-k. On the grid with HN, A also removes 168 EGR captures where RICH_MISFIRE is not a candidate (EGR wiki HC is "100–1500+"); B removes only the 24 RICH_MISFIRE captures (366+102+6 kept vs A's 258+42+6). |
| R4 mechanism (other) | — | C: change the classify order in `rule_engine.py` | Needs a new path and a second ranking change; R3 wants one shared filter. |
| R4 scope | only above `ungated_co_max` | all co | Keeps "co <= ungated_co_max matches as on base" (R2). |
| Helper key check | gate only when both keys present | gate on the flag alone | Same fail-open pattern as `_deposit_misfire_cleared`; an entry without the keys is not gated. |
| Test count | n = 12 | 11 | Separate premise test makes the g fixture's INVALID status visible in the count. |

### R5 — every new pair

`C:/4DApp/recheck/scratch/t982/pairs.py` (base vs co max 2.5, in memory):
- raw `find_overlaps` new: `[('EGR_STUCK_OPEN', 'O2_SENSOR_BIASED_LOW')]` (they touch at the hc == 100 face;
  co 1.8-2.5, o2 0.0-0.3, λ 0.80-0.95).
- `find_uncovered_overlaps` new: the same one pair; left: none.
- specificity ratio 0.0105 < 0.95 → the audit resolves it by the specificity gap; `truly_unresolved` is unchanged.
- `("EGR_STUCK_OPEN", "RICH_MISFIRE")` (ratio 0.9904) stays in `gate_exposed_t_aud_934`: R4 resolves only HC >
  `rich_ndir_hc_min` above co 0.5; the co == 0.5 face and HC 300-1000 at λ < 1.0 stay open. New comment:
  `# T-AUD-982: EGR co max 2.5 (963-Q18); above co 0.5 EGR needs a normalising 2500 RPM reading and gives way to
  RICH_MISFIRE at HC > rich_ndir_hc_min (R4). The co == 0.5 face and HC <= rich_ndir_hc_min stay open.`

### Gates this plan adds

| gate | checked on | runs over | false pass | false fail | changes later steps |
|---|---|---|---|---|---|
| R2 `_egr_co_band_normalised` | 1080 valid idle grid readings × {no high, HN, same} on EGR DNA (`sim.py`) | every `apply_differentiators` call for any entry with both keys — today EGR_STUCK_OPEN only; `classify`, `rank_candidates`, `_definitive_match` RPM routes (route call passes `[]`, so no effect) | a non-EGR rich car whose 2500 RPM reading normalises (e.g. 6 EVAP_CANISTER_SATURATED grid readings move to EGR: out of scope, T-AUD-993) | a real EGR fault with co > 0.5 and no or an INVALID 2500 RPM reading (stays as on base) | yes: removes EGR before R4 and before the LEAN/timing blocks |
| R4 `_resolve_egr_rich_misfire_cosurvival` | same grid; cases j | same calls | EGR fault with HC > 1000 and co > 0.5 that also fits RICH_MISFIRE goes to RICH_MISFIRE (by ruling R4) | none known; HC == 1000 exactly keeps EGR (strict `>`, as `rich_box_gated`) | yes: runs on the post-loop survivors |

Grid evidence (option B): with HN, 0 readings where classify moves and rank top disagrees (`moved-and-split 0`);
with no high or same-as-idle high, 0 moves.

### Commands and the paths they write

1. Write the R6 test file; run Verification step 1 on BASE code → record the red (a, k fail). Writes the test file.
2. Edit ontology (EGR_STUCK_OPEN entry), `resolution.py` (two helpers + two calls), `test_ontology.py`
   (one assert), `test_validators.py` (one comment).
3. `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath ...` on the touched
   `.py` files (no writes).
4. Mutants, in memory: `C:/4DApp/recheck/scratch/t982/mutants.py` patches `resolution._egr_co_band_normalised` /
   `_resolve_egr_rich_misfire_cosurvival` with the six mutants and runs `pytest.main` on the new file; expect b, d, e,
   f, g, j to fail respectively. Writes only under `C:/4DApp/recheck/`.
5. Verification steps 1-5; anti-orphan grep for `normalises_at_2500_rpm`, `ungated_co_max` and both helpers.
6. Commit by explicit path on `audit-T-AUD-fixes-20261211`; write RESULT.

Plan stop: 2026-12-16T20:50:01Z. Waiting for Cowork's review in `corrections/`.

## Implementation (redispatch 2026-12-16T20:52:43Z, correction 1: plan APPROVED, option B, n = 12)

Correction 1 has no `### Plan-time digest ###` table, so no digest was recomputed. HEAD on redispatch: `9793378e`
(Cowork's approval commit on top of `dcaf90f8`; docs only).

Red gate (new file on BASE code, before any production edit):
```
FAILED tests/unit/test_t_aud_982_egr_co_gate.py::test_egr_co_gate[a] - INCOMPLETE_OXIDATION != EGR_STUCK_OPEN
FAILED tests/unit/test_t_aud_982_egr_co_gate.py::test_egr_co_gate[k] - UNCLASSIFIED != EGR_STUCK_OPEN
2 failed, 10 passed in 0.56s
```

Mutants (`C:/4DApp/recheck/scratch/t982/mutants.py`, in memory, patches the two helpers and runs the new file):
```
MUTANT drop gate expect b failed ['b', 'c', 'd', 'e', 'f', 'g'] KILLED
MUTANT drop hc expect d failed ['d'] KILLED
MUTANT drop co expect e failed ['e'] KILLED
MUTANT drop lambda expect f failed ['f'] KILLED
MUTANT drop validity expect g failed ['g'] KILLED
MUTANT drop r4 expect j failed ['j'] KILLED
```

## VERIFICATION GATE

```
1. 12 passed in 0.47s                                  (n = 12; base: no tests ran)
2. 595 passed, 1 skipped, 4 deselected in 34.13s       (583 + 12; no failed, no error)
3. 322 passed in 31.65s                                (= base)
4. labs/gaslab/gaslab/resolution.py:4
   labs/gaslab/gaslab/data/gas_lab_ontology.yaml:3
5. (before commit)  M ontology.yaml, M resolution.py, M test_ontology.py, M test_validators.py,
   ?? test_t_aud_982_egr_co_gate.py, ?? progress_notes/T-AUD-982.md — all in Files to touch
```
Previous decisive failure absent: a and k now give EGR_STUCK_OPEN on classify and rank top.

Task-end gate items: py_compile OK (4 .py files); `ruff check` All checks passed; `ruff check --select S`
resolution.py All checks passed, test files 65 × S101 (`assert` in pytest tests, the suite's convention, not a
security finding); pyright 1.1.410: 0 errors, 0 warnings (4 files); deployed-layout import `from wired import
diagnose` → IMPORT_OK. baseline.sh and isolation.py: NOT RUN (gaslab-only change; the task's Verification names the
gaslab and apps/wired suites, both run above).

## CODE REVIEW

Verdict: CLEAN.
- Scope: diff is the EGR_STUCK_OPEN entry (3 lines), two helpers + two calls in `resolution.py`, one assert/docstring
  in `test_ontology.py`, one comment in `test_validators.py`, the new test file. `_deposit_misfire_cleared`,
  `rule_engine.py`, `ranking.py` untouched.
- Provenance: 2.5 and the flag cite GASWIKI-06B §FAULT_EGR_STUCK_OPEN (963-Q18); 0.5 cites T-AUD-534 W1653; the R4 HC
  threshold is read from `collision_rule.rich_ndir_hc_min`, no new literal.
- Anti-orphan: `normalises_at_2500_rpm` and `ungated_co_max` are read in `resolution.py`; both helpers are called in
  `apply_differentiators`.
- R5: `test_collision_audit_no_unresolved_overlaps` passes unchanged in its set; the new raw pair
  (EGR_STUCK_OPEN, O2_SENSOR_BIASED_LOW) is resolved by the specificity gap (ratio 0.0105).
- Boundary: co == 0.5 is ungated (`<=`), HC == 1000 keeps EGR (strict `>`), as `rich_box_gated`.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + plan | 2026-12-16T20:45:58Z | 2026-12-16T20:50:01Z | 4 | ABSENT |
| implementation + verification | 2026-12-16T20:52:43Z | 2026-12-16T20:56:37Z | 3 | ABSENT |
| total | 2026-12-16T20:45:58Z | 2026-12-16T20:56:37Z | 10 | ABSENT |
