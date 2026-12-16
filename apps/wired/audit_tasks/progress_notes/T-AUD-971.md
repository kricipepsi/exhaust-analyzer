# T-AUD-971 progress note — RICH/LEAN widening

Task: `apps/wired/audit_tasks/T-AUD-971_rich_lean_widening_971(3).md` (plan: REQUIRED). Dispatch 1: plan gate.

## Baseline (First action, Preconditions, Verification on base)

```
$ cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD
audit-T-AUD-fixes-20261211
4c6a36af
```
- No `git status` line. BASE = `4c6a36af`. The task measured on `c872fd37`; `git diff --stat c872fd37 HEAD` shows only
  task documents (PROGRESS.md, the task file, `authoring/T-AUD-971.author.md`). No code difference.
- Preconditions: no `MISSING` line, then `1`, `1`, `1`.
- Verification step 1 on base: `no tests ran in 0.18s` (file absent).
- Verification step 2 on base: `467 passed, 1 skipped, 4 deselected in 37.94s` (= P3).
- P1, P2, P4, P5, P6 and P7 confirmed with their pinned commands (ontology lines 111-120, 123-132, 171-180; wiki lines
  44 and 49; ledger line 110).

## Readiness challenge

- (a) Starting state matches the task: clean tree, named branch, suite count = P3, the three precondition literals
  present once each. HEAD `4c6a36af` differs from the measured `c872fd37` by documents only.
- (b) Test fails for the intended reason (simulated; the file is written at redispatch, red run first): on BASE,
  (a) λ 0.93/0.95/0.96 give `UNCLASSIFIED` (RICH co2 max 13.0); (b) hc 450 gives `INCOMPLETE_OXIDATION` (RICH hc
  max 300); (b2) hc 450 in the VRDR/GDI box gives `VACUUM_REGULATOR_DIAPHRAGM_RUPTURE` / `GDI_HPFP_INTERNAL_SEAL_LEAK`;
  (c) co 0.3 gives `O2_SENSOR_BIASED_HIGH` or `UNCLASSIFIED`, co 0.45 gives `EXHAUST_AIR_LEAK` (LEAN co max 0.1, and
  the collision rule). All are the old bounds, not a harness error.
- (c) Independent expected values: Brettschneider λ via `gaslab.brettschneider.lambda_chem` for every case (a)
  0.929/0.949/0.959, (b) 0.869, (b2) 0.835, (c) 1.113-1.138, all inside the target box. With R1 + R4 applied in
  memory, every case returns the expected state on both sensor types. R1 alone gives exactly the 3 suite failures the
  Context names.
- (d) No contradiction prevents implementation. Two soft spec findings (S1 count m, S2 the R6(b) reading is outside
  the R2 overlap) are recorded in `T-AUD-971.blocker.json` with the interpretation taken.
- (e) Teach-back: RICH_MIXTURE hc max goes to 500 and co2 max to 14.6, and LEAN_MIXTURE co max goes to 0.5. The
  collision rule's leak arm stops claiming undiluted lean exhaust that matches LEAN_MIXTURE above the leak box's
  co2 max. The decisive check is the new test file: rich λ 0.93-0.96 and hc 450 readings give RICH_MIXTURE, and
  undiluted lean co 0.3/0.45 readings give LEAN_MIXTURE. These cases fail on BASE and pass after, and the full gaslab
  suite reads 496 passed.

## Assumptions worked past

- A1. The R6 `_dna()` is the T-AUD-975 helper (PORT, catalyst, Euro 4) with `upstream_o2_type` as a parameter. For
  (b) and (b2) the new file adds a `fuel_delivery_type` parameter (default `"PORT"`), because R6(b) asks for NON_GDI
  and GDI and the T-AUD-975 helper fixes PORT.
- A2. `tests/fixtures/synthetic_grid.py:58` says "Escapes RICH_MIXTURE (hc > 300)". Its probe is at hc 600 and still
  escapes (600 > 500), so only the number in the comment is stale. `tests/fixtures/` is outside `### Files to touch ###`
  (only `tests/unit/`), so it stays. Cowork can fix it in its resync.
- A3. Throwaway copies. Before I knew that `impl_guard` refuses writes under `C:/4DApp/recheck/`, I copied
  `labs/gaslab` + `harness` with `cp` to `C:/4DApp/recheck/t_aud_971/` (an incomplete copy without harness) and
  `C:/4DApp/recheck/t971/{base,r1}` (r1 has the three R1 YAML values set with `sed`). When the Write tool was refused
  for `recheck/t971/sim.py`, I made no more file writes. All later simulations ran as stdin scripts against the repo
  package with the ontology patched in memory. The copies hold no repo change; Cowork can archive or delete them.

## Plan

### Approach

1. **R1, the ontology** (`gas_lab_ontology.yaml`, three lines; each keeps its comment, replaces the stale part, and
   appends `; T-AUD-971`):
   - line 115 `hc:  { min: 0,   max: 500 }     # wiki: GAS_WIKI §7.2 — normal–moderate; 350–500 ppm at CO 3–5 % (no misfire); T-AUD-971`
   - line 117 `co2: { min: 0.0, max: 14.6 }    # wiki: GAS_WIKI §7.2 — ≤ 14.6 % (dry mass balance at the box's λ max 0.97); T-AUD-971`
   - line 128 `co:  { min: 0.0, max: 0.5 }     # wiki: GAS_WIKI §7.3 — ≤ 0.5 % (0.1–0.45 % with a lit TWC; compensated leaks); T-AUD-971`
2. **R4, the leak path.** Measured: the leak for co 0.35-0.45 does not come from bound matching. The leak box co2 max
   is 13.0, so the box cannot match co2 13.2/13.4. It comes from the **collision rule's leak arm** in
   `rule_engine._definitive_match` (`co > co_tier_max` 0.3 with a catalyst, `o2 > 2.0`, `co + co2 < 15.0`,
   `hc <= 100` → `EXHAUST_AIR_LEAK`). That is why co 0.25/0.3 are LEAN and co 0.35/0.45 are the leak. Edit: one new
   helper and one added condition on that arm.
   ```python
   def _is_undiluted_lean_mixture(reading: GasReading, ontology: dict) -> bool:
       """Return whether a collision-band reading is undiluted lean exhaust, not an exhaust air leak.

       At or above the dilution edge (T-AUD-575) and above the leak box's own CO2 max, a reading inside the
       LEAN_MIXTURE box is a closed-loop compensated intake leak (GASWIKI-05 FAULT_LEAN_MIXTURE
       ``[T-AUD-968: 963-Q06]``, CO 0.1-0.45 % with a lit TWC). Source: T-AUD-971 R4.
       """
       faults = ontology.get("faults", {})
       leak_co2_max = faults.get(ChemicalSignature.EXHAUST_AIR_LEAK.value, {}).get("signature", {}).get(
           "co2", {}).get("max", 13.0)  # wiki: GAS_WIKI §7.7 — low
       lean = faults.get(ChemicalSignature.LEAN_MIXTURE.value, {}).get("signature")
       return (
           lean is not None
           and not _leak_co_floor_waived(reading, ontology)
           and reading.co2 > leak_co2_max
           and _signature_matches(lean, _signature_values(reading))
       )
   ```
   In the collision leak arm: `and not _is_undiluted_lean_mixture(reading, ontology)  # T-AUD-971 R4`. A skipped
   reading falls through to the RICH_MISFIRE arm, which needs λ < 1.0 and so never fires for these readings, and then
   to bound matching, where LEAN_MIXTURE matches. `ranking.py` calls the same `_definitive_match`, so the ranked list
   agrees with `classify`. Signature: `(GasReading, dict) -> bool`, raises nothing; it reads ontology values with
   cited fallbacks and adds no new numeric literal.
3. **R2.** Mechanism measured: at hc 300-500, λ ≤ 0.85, the candidates are RICH_MIXTURE, VRDR, GDI_HPFP (+ catch-alls).
   `_candidate_rank` picks RICH_MIXTURE: (False, 38.10) against VRDR and GDI_HPFP (False, 77.44) and the catch-alls
   (True, …). RICH is the more specific box on the unit-free scale, so it wins on both NON_GDI and GDI DNA. The ranks
   are coupled to the median widths (T-AUD-987); (b2) catches a change there. The new file's case (b2) pins it, and it asserts that VRDR and GDI_HPFP are among the
   candidates so the case cannot pass vacuously. `test_rule_engine.py::test_dna_gate_suppresses_gdi_fault` moves hc 500
   → 600 (comment: wiki > 300; hc 500 is the RICH_MIXTURE edge, T-AUD-971). Measured at hc 600: NON_GDI → VRDR,
   GDI → GDI_HPFP.
4. **R3.** One trim-gated probe each in `test_rule_engine_reachability.py::_collect_reachable` (with `dna_variants[0]`,
   NARROWBAND) and `test_validators.py::test_chemical_signature_30_values_emit` (with `dna_default`, NARROWBAND):
   `GasReading(hc=50, co=4.7, co2=12.2, o2=0.15, nox=50)` (the O2_SENSOR_BIASED_LOW box midpoint), `fuel_trim=15.0`,
   labelled like the grammar-gated probes ("Trim-gated: O2_SENSOR_BIASED_LOW … T-AUD-975 separator, T-AUD-971 R3").
   Measured: no trim → RICH_MIXTURE; +15 → O2_SENSOR_BIASED_LOW. `DEFERRED_UNREACHABLE` is not changed.
   Also in `test_chemical_signature_30_values_emit`, the manual VRDR probe ("escape RICH_MIXTURE (hc > 300)", hc 301)
   now returns RICH_MIXTURE (measured), so the probe is dead. It moves to hc 600 with the comment "hc > 500,
   T-AUD-971". Measured at hc 600: VRDR.
5. **R5 overlap pairs** (Cowork's five reproduced with `find_uncovered_overlaps` on R1 in memory; none removed).
   Raw-specificity ratios 0.072, 0.772, 0.032, 0.268, 0.48 are all < 0.95, so `test_collision_audit_no_unresolved_overlaps`
   does not newly report any of them. It passed on the R1 suite run and stays exact with no `REASONING_RESOLVED` edit.
   Each pair, gridded at 11 points per gas over the overlap box, λ from `lambda_chem`:
   | pair | valid reading in overlap | winner | right? |
   |---|---|---|---|
   | CAM_TIMING_ADVANCED / LEAN_MIXTURE | none: o2 is pinned at 2.5 and λ over the box is 1.095-1.114, above the shared λ max 1.08 (fine grid, 41 pts/axis) | n/a | n/a: an empty overlap |
   | CAM_TIMING_RETARDED_MAP / RICH_MIXTURE | yes, e.g. hc 400, co 3.5, co2 10.5, o2 0.0, nox 0 (λ 0.871, VALID) | CAM_TIMING_RETARDED_MAP on all 211,594 valid grid classifications (rank 10.56 vs 38.10) | Kept and **flagged**. It is the base result: on base RICH_MIXTURE was not a candidate above hc 300, so R1 changes nothing for these readings. But the claim rests on rank alone without the wiki's 2500 RPM confirmation, the same evidence gap R2 ruled against. Changing it needs rank or route logic: `_candidate_rank` is T-AUD-987 and out of scope. Cowork rules whether a follow-up row is owed. |
   | EGR_DILUTION_MISFIRE / RICH_MIXTURE | only on the λ = 0.97 surface at hc 500, co 0.5 (measure zero) | RICH_MIXTURE (or a third fault): EGR_DILUTION_MISFIRE is `requires_dtc` and never a candidate | Yes: gaslab v1 has no DTC input (T-AUD-506) |
   | INCOMPLETE_COMBUSTION / LEAN_MIXTURE | yes, only at co = 0.5 exactly, e.g. hc 200, co 0.5, co2 7.8, o2 6.4, nox 0 (λ 1.494, VALID) | LEAN_MIXTURE (23,870); CAM_TIMING_RETARDED_MAF (88) where its narrower box also matches | Yes: the wiki LEAN text says CO ≤ 0.5 % and HC < 300; the rank margin is small (80.36 vs 82.47), see risks |
   | RICH_MIXTURE / WORN_PISTON_RINGS | none: co is pinned at 0.5, co2 14.5-14.6, λ over the box is 0.974-1.005, above the shared λ 0.97 (fine grid) | n/a | n/a: an empty overlap |
6. **R6 tests.** NEW `labs/gaslab/tests/unit/test_t_aud_971_rich_lean_widening.py`, `STABILIZED_IDLE`, no fuel trim:
   - (a) hc 150, o2 0.1, nox 50; co/co2 2.55/13.63, 1.81/14.13, 1.44/14.37 × WIDEBAND, NARROWBAND → RICH_MIXTURE (6)
   - (b) hc 450, co 4.45, co2 12.37, o2 0.1, nox 20 × NON_GDI, GDI × 2 sensors → RICH_MIXTURE (4)
   - (b2) R2 overlap: hc 450, co 5.0, co2 10.0, o2 0.1, nox 20 (λ 0.835) × NON_GDI, GDI × 2 sensors → RICH_MIXTURE, and
     VRDR and GDI_HPFP are in `_matching_fault_candidates` (4) (S2)
   - (c) hc 100, nox 50, co 0.3 and 0.45 × co2/o2 13.4/2.6 and 13.2/2.9 × 2 sensors → LEAN_MIXTURE (8)
   - (d) one case per R1 edge read from the loaded ontology (RICH hc max 500, RICH co2 max 14.6, LEAN co max 0.5): the
     edge equals the ruling, a point inside the rest of the box matches at the edge, and edge + 0.01 does not (3)
   - **n = 25.** In `test_t_aud_975_rich_vs_o2_low.py`: λ 0.93 joins `_RICH_CASES` and the exclusion comment goes.
     `_RICH_CASES` parametrises two tests, so this adds **m = 4** cases (S1). Measured: λ 0.93 → RICH_MIXTURE with no
     trim and with -15 on both sensors.
   - Verification step 2 expected after: **467 + 25 + 4 = 496 passed, 1 skipped, 4 deselected.**

### Choices this task leaves open

| choice | taken | rejected | why |
|---|---|---|---|
| R4 narrowing | condition on the collision leak arm: not waived (co + co2 ≥ 12.0) AND co2 > leak co2 max AND the reading matches the LEAN_MIXTURE signature | (i) a literal `co <= 0.45` cap; (ii) a higher `co_tier_max`; (iii) the same guard without the LEAN match | (i) adds an uncited literal and leaves co 0.45-0.5 to the leak, although the box and the wiki say ≤ 0.5; (ii) also moves the RICH_MISFIRE arm and every T-GASA collision test; (iii) would also pull o2 2.0-2.5 or co > 0.5 readings out of the leak into no box (UNCLASSIFIED), wider than the ruling |
| R2 pin | add (b2) inside the VRDR/GDI box | rely on (b) only | (b) is at λ 0.869, outside the λ ≤ 0.85 box, so it never meets VRDR/GDI (S2) |
| R3 probe values | literal midpoint like the neighbour probes | compute from the ontology | matches the existing probe style; the trim separator is the thing under test |
| VRDR manual probe | move hc 301 → 600 | leave it | at hc 301 it now returns RICH_MIXTURE, so the probe no longer tests what its comment says |
| co2 comment | cite the dry mass balance at λ 0.97 | quote the wiki "< 14 %" | R1 rules 14.6 from the box's own λ max; the wiki text resync is Cowork's (Out of scope) |
| CAM_TIMING_RETARDED_MAP / RICH | leave the rank result, flag it | add a resolution now | no in-scope mechanism; `_candidate_rank` is T-AUD-987 |

### The new gate (R4): populations, false pass and false fail

- Checked on: (1) the full gaslab suite run in-process with R1 + the guard patched in memory: `3 failed, 464 passed`
  (the same three R2/R3 tests as R1 alone), and the guard fired on **0** suite readings, so no T-AUD-575 / T-AUD-555 /
  T-GASA test changes; (2) a sweep of 150,822 readings (hc {0, 50, 100} × co 0-1.0 step 0.05 × co2 10-14 step 0.2 ×
  o2 1.5-6 step 0.25 × WIDEBAND/NARROWBAND × trim None/+10/-10): **1,278 changed, all EXHAUST_AIR_LEAK →
  LEAN_MIXTURE, validity unchanged.**
- Runs over: every `classify` and `ranking` call that reaches the collision leak arm (catalyst co > 0.3 or no-cat
  co > 1.5, o2 > 2.0, co + co2 < 15, hc ≤ 100).
- False pass (a real leak called LEAN): an exhaust leak with low dilution (co + co2 ≥ 12, co2 > 13). R4 rules that
  population as a compensated intake leak (P5), so this is the ruled cost.
- False fail (lean exhaust still called a leak): an undiluted lean reading with o2 2.0-2.5 or co2 ≤ 13.0, or with
  λ outside 1.05-2.5. These are outside the ruling's population and keep their base result.
- Step-order effect: the guard sits in `_definitive_match`, before bound matching. The readings it releases then meet
  bound matching and the T-AUD-979 trim separator. The sweep includes trim ±10 and shows no outcome other than LEAN.

### Commands at redispatch (and the paths they write)

1. Write the new test file (writes `labs/gaslab/tests/unit/test_t_aud_971_rich_lean_widening.py`); run Verification
   step 1 on BASE ontology → expect red for (a), (b), (b2), (c) and (d); record the failure lines here (criterion 2).
2. Edit the three YAML lines (`gas_lab_ontology.yaml`); edit `rule_engine.py` (helper + one condition); edit
   `test_rule_engine.py`, `test_rule_engine_reachability.py`, `test_validators.py`, `test_t_aud_975_rich_vs_o2_low.py`.
3. Mutants in memory (stdin script, no file write): revert RICH co2 max → (a) fails; revert RICH hc max → (b) and
   (b2) fail; revert LEAN co max → (c) fails; remove the R4 condition → (c) co 0.45 fails.
4. Verification steps 1-4; the task-end gates: `py_compile`, `py -m ruff check`, `ruff --select S`,
   `pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on the touched .py files; import sanity; anti-orphan grep
   for `_is_undiluted_lean_mixture`; `audit/tools/isolation.py` (writes nothing).
5. Commit 1 (code + tests, by pathspec, on `audit-T-AUD-fixes-20261211`); then write
   `progress_notes/T-AUD-971.md` and `results/RESULT_T-AUD-971.md` and commit them (commit 2).

## PLAN READY

Stopped before the first edit (plan gate). No repo file other than this note and its `.blocker.json` sibling is
written.

## Redispatch 1 (plan APPROVED, `corrections/T-AUD-971_plan_correction_1.md`)

- Start state: `git status --porcelain` empty; branch `audit-T-AUD-fixes-20261211`; HEAD `7e21c0bb` (Cowork's approval
  commit on top of BASE `4c6a36af`; it holds only documents). The correction has no `### Plan-time digest ###` table.
- Correction F1 is implemented: `_is_undiluted_lean_mixture(reading, engine_state, ontology)` returns False unless
  `engine_state.value` equals the LEAN_MIXTURE `operating_state`. Case (e) is added, so n = 29 and step 2 expects 500.

### Red gate (criterion 2), new file on the BASE ontology and code

`25 failed, 4 passed`: every (a), (b), (b2), (c) and (d) case fails and (e) passes. (e) is a guard that keeps the
base result; the `no_state` mutant below proves it is live. The failure lines, grouped:
```
6 assert UNCLASSIFIED == RICH_MIXTURE            (a)
4 assert INCOMPLETE_OXIDATION == RICH_MIXTURE    (b)
2 assert VACUUM_REGULATOR_DIAPHRAGM_RUPTURE == RICH_MIXTURE, 2 assert GDI_HPFP_INTERNAL_SEAL_LEAK == RICH_MIXTURE  (b2)
4 assert EXHAUST_AIR_LEAK == LEAN_MIXTURE, 3 O2_SENSOR_BIASED_HIGH == LEAN_MIXTURE, 1 UNCLASSIFIED == LEAN_MIXTURE  (c)
assert 300 == 500; assert 13.0 == 14.6; assert 0.1 == 0.5   (d)
```

### Mutants (in memory: ontology or helper patched in a stdin script, no file written)

| mutant | new-file result | killed by |
|---|---|---|
| RICH co2 max back to 13.0 | 7 failed, 22 passed | (a) ×6, (d) co2 |
| RICH hc max back to 300 | 9 failed, 20 passed | (b) ×4, (b2) ×4, (d) hc |
| LEAN co max back to 0.1 | 9 failed, 20 passed | (c) ×8, (d) co |
| R4 engine-state check dropped | 4 failed, 25 passed | (e) ×4 |
| R4 condition removed | 4 failed, 25 passed | (c) co 0.45 ×4 |

## VERIFICATION GATE

| step | command | expected | output |
|---|---|---|---|
| 1 | new file | 29 passed | `29 passed in 0.53s` |
| 2 | gaslab suite | 467 + 29 + 4 = 500 | `500 passed, 1 skipped, 4 deselected in 35.93s` |
| 3 | `grep -n "T-AUD-971" …ontology.yaml` | the three R1 lines | lines 115 (hc), 117 (co2), 128 (co); no R4/R5 YAML line was planned |
| 4 | `git status --porcelain` | nothing for this row's files after the commits | empty after commit `44ba1231` (before the docs commit) |

Previous decisive failure absent: the 3 R1-only failures (`test_dna_gate_suppresses_gdi_fault`,
`test_all_chemical_signature_values_reachable`, `test_chemical_signature_30_values_emit`) pass in the 500.

Task-end gates (skill `writing-4dapp-python-code`):
1. Syntax: `ast.parse` on the 6 touched .py files: all parse. I did not use `py_compile`, because it writes
   `__pycache__` into the tree. `py -m ruff check`: `All checks passed!`. `ruff --select S`: `rule_engine.py` "All
   checks passed!"; the test files show only S101 (`assert`, the pytest idiom; 210 hits, the same in the neighbour tests).
2. `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe <6 files>`: `0 errors, 0 warnings, 0 informations`.
3. Import sanity (deployed layout): `import ok`.
4. Scoped tests: the gaslab suite above (it covers every touched file).
5. `bash audit/tools/baseline.sh` (2m01s): comlab 1293 passed, 5 skipped; dnalab 27; dtclab 618; gaslab 500 passed,
   1 skipped, 4 deselected; obdlab 667; symptomlab 72; vinlab 448 passed, 8 skipped; apps/wired 322; apps/ui 169. No
   `failed` or `error` line. Exit 1 comes from its last command, `isolation.py` (`violations: 1`,
   `labs\comlab\registry\tests\test_t_aud_775_d8.py:5 comlab -> dtclab.schemas.vocabulary`). That is pre-existing and
   not in a file I touched.
6. No audit probe covers this row: NOT RUN (none named).
7. `audit/tools/isolation.py`: `violations: 1` (≤ 4).
8. Anti-orphan: `_is_undiluted_lean_mixture` is read at `rule_engine.py:471` (the collision leak arm).
9. Diff review: done; see CODE REVIEW.
10. `git status --porcelain`: only this row's paths; `case_library.html` was not touched (the registry suite was not run).

Verdict: **CLEAN**.

## CODE REVIEW

- Scope: 7 paths, all in `### Files to touch ###`. Ontology: the 3 R1 lines only. `rule_engine.py`: one helper and
  one condition on the collision leak arm (the R4 path the plan names). Tests: R2 (hc 500 → 600), R3 (two trim-gated
  probes), the VRDR manual probe hc 301 → 600, λ 0.93 in `_RICH_CASES`, and the new file. No out-of-scope item was
  touched (`_candidate_rank`, EGR_STUCK_OPEN, the misfire pair, the wiki).
- Contracts: no new payload field.
- Provenance: the helper adds no new numeric literal except the cited fallback `13.0  # wiki: GAS_WIKI §7.7 — low`
  (the leak box co2 max). Every changed YAML line keeps its comment, carries the new source text and ends `; T-AUD-971`.
- Boundaries: no cross-lab import.
- Tests: no network; every case reads the shipped ontology.
- Findings: none blocking. Note: `ranking.py` calls `_definitive_match` positionally with `engine_state`, so the ranked
  list gets the same guard.

## Redispatch 2 (result correction 2, `corrections/T-AUD-971_result_correction_2.md`)

- Start state: `git status --porcelain` empty; branch `audit-T-AUD-fixes-20261211`; HEAD `de25493c` (Cowork's
  correction commit on top of my `e75a57b6`). History is not rewritten; the fix is a new commit.
- Fix: `_is_undiluted_lean_mixture` also requires `co + co2 + o2 <= sum_valid_max`. The value is read with the same
  lookup and cited fallback as `_definitive_match` (`validity_gates.exhaust_gas_triangle.sum_valid_max`, 17.5); no
  new literal.
- Test (f), added first: hc 60 co 0.31 co2 13.1 o2 4.5 and hc 100 co 0.45 co2 13.2 o2 4.3 (sums 17.91, 17.95), no
  trim, STABILIZED_IDLE, both sensors → EXHAUST_AIR_LEAK. **Red before the fix** on `de25493c`: `4 failed, 29 passed`,
  each `assert LEAN_MIXTURE == EXHAUST_AIR_LEAK`.
- After: step 1 `33 passed in 0.43s`; step 2 `504 passed, 1 skipped, 4 deselected in 35.99s` (467 + 33 + 4); step 3
  the same three R1 lines; step 4 empty after commit `bbadb8fc`.
- Mutants (in memory): RICH co2 → 7 failed (a ×6, d); RICH hc → 9 (b ×4, b2 ×4, d); LEAN co → 9 (c ×8, d); state
  check dropped → 4 (e); R4 condition removed → 4 (c co 0.45); **sum condition dropped (`sum_valid_max` set to 99 in
  memory) → 4 (f ×4)**, and nothing else fails.
- Gates on the 2 touched .py files: `ast.parse` ok; ruff `All checks passed!`; ruff S clean on `rule_engine.py`
  (test file: S101 only, 11); pyright `0 errors, 0 warnings, 0 informations`; `import ok`; isolation `violations: 1`
  (pre-existing). `baseline.sh`: comlab 1293/5 skipped, dnalab 27, dtclab 618, gaslab 504/1/4, obdlab 667,
  symptomlab 72, vinlab 448/8, apps/wired 322, apps/ui 169; no failed/error line.
- Verdict: **CLEAN**.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + simulation + plan | 2026-12-16T08:06:03Z | 2026-12-16T08:19:19Z | 13 | ABSENT (no context meter in this session) |
| redispatch: implement + verify + docs | 2026-12-16T08:24:25Z | 2026-12-16T08:30:36Z | 6 | ABSENT (no context meter in this session) |
| redispatch 2: correction 2 fix + verify + docs | 2026-12-16T08:34:15Z | 2026-12-16T08:38:56Z | 4 | ABSENT (no context meter in this session) |
