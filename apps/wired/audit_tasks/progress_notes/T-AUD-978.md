# T-AUD-978 progress note: resolution.py cam-timing bands

Task: `repo/apps/wired/audit_tasks/T-AUD-978_resolution_cam_bands_978(2).md`. plan: NONE.

## Baseline (BASE)

`cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD`:
- no `git status` line
- `audit-T-AUD-fixes-20261211`
- `4b35c252` = BASE

Preconditions: no `MISSING` line; count `5`.

Verification on BASE:
1. `no tests ran in 0.43s` (file absent)
2. `379 passed, 1 skipped, 4 deselected in 44.94s`
3. no line
4. no line

## Readiness

- (a) Starting state matches: clean tree, branch `audit-T-AUD-fixes-20261211`, HEAD `4b35c252`; precondition count 5; suite `379 passed, 1 skipped, 4 deselected` equals the authoring count.
- (b) Each sample is dropped on BASE only by its R1 comparison: with the same readings and only the R1 quantity moved inside the old band (control), the fault survives (table below). So the new tests fail for the intended reason.
- (c) Decisive values derived independently with `lambda_chem` (table below): each R1 quantity sits strictly between the old and the new edge. Expected on BASE `[]`; expected after R1 `[<fault>]`.
- (d) No contradiction. The three faults have no `dna_gate` and no `differentiator_edges` (checked with `load_ontology()`), so the DNA view cannot drop them.
- (e) Teach-back: widen the five R1 comparisons in `apply_differentiators` to the ontology/wiki bands and add five tests where a reading between the old and the new edge keeps its cam fault. The decisive check is the new file: `5 failed` on BASE, `5 passed` after, and the full gaslab suite at `384 passed, 1 skipped, 4 deselected`.

### Samples (derived on BASE, `C:/4DApp/.venv/Scripts/python -c ...` calling `lambda_chem` and `apply_differentiators`)

All readings `GasReading(hc, co, co2, o2, nox)`. DNA = `test_resolution._dna()` defaults.

| case | fault | idle reading | λ idle | high reading | λ high | R1 quantity (old -> new band) | BASE result | control (R1 quantity in old band) |
|---|---|---|---|---|---|---|---|---|
| 1 | RETARDED_MAF | 1500, 0.5, 13.0, 4.7, 200 | 1.1522 | 250, 0.2, 14.0, 1.5, 300 | 1.0579 | idle O2 4.7 (≤4.5 -> ≤5.0) | `[]` | idle O2 4.4 (λ 1.1375) -> survives |
| 2 | RETARDED_MAF | 1500, 0.5, 13.0, 3.0, 200 | 1.0692 | 250, 0.2, 14.0, 1.5, 300 | 1.0579 | idle λ 1.0692 (≥1.08 -> ≥1.05) | `[]` | idle O2 3.5 (λ 1.0936) -> survives |
| 3 | RETARDED_MAF | 1500, 0.5, 13.0, 3.5, 200 | 1.0936 | 200, 0.15, 10.0, 0.8, 300 | 1.0380 | high O2 0.8 (≥1.0 -> ≥0.6) | `[]` | high O2 1.1 (λ 1.0585) -> survives |
| 4 | RETARDED_MAP | 800, 2.5, 11.0, 0.2, 5 | 0.8950 | 200, 1.8, 11.0, 0.2, 200 | 0.9400 | idle λ 0.8950 (≤0.88 -> ≤0.91) | `[]` | idle CO 3.5 (λ 0.8708) -> survives |
| 5 | ADVANCED | 400, 0.6, 13.5, 1.5, 200 | 1.0390 | 100, 0.2, 10.0, 0.4, 500 | 1.0153 | high O2 0.4 (≥0.80 -> ≥0.2) | `[]` | high O2 0.9 (λ 1.0495) -> survives |

## Assumptions worked past

- Case 4 uses idle λ 0.8950, not the 0.90 in the R2 example ("for example"); it is inside (0.88, 0.91].
- Cases 3 and 5 use CO2 10.0 % at 2500 rpm to reach the λ_high band with the low O2; the block has no CO2 gate.
- The test file declares a module-level `_DNA` (the `test_resolution._dna()` defaults) and builds `GasReading` directly, as the sibling `test_t_aud_673_*` files do, instead of importing private helpers across test modules. It calls `apply_differentiators` with the same argument shape as the CHI-1 tests (`[fault], idle, dna, ontology, reading_high=...`).
- `_cam_map_idle` in `test_resolution.py` documents λ≈0.755, but `lambda_chem` of it is 0.8383, inside the new MAP band [0.82, 0.91]; the CHI-1 tests stay green. The stale docstring is outside the write scope and is left as it is.
- Two R1 lines also narrow a band (MAF 2500 O2 max 2.5 -> 2.0; MAP idle λ min 0.75 -> 0.82). R1 mandates them; R2 tests only the widened edge of each line, as specified. The full suite stays green, so R3 does not trip.
- Cowork committed `16f1c1fe ledger: register T-AUD-980` (only `apps/wired/audit_tasks/PROGRESS.md`) on this branch at 20:11:35Z, after BASE and before my commit. It is not mine; I did not touch it.

## Red gate (BASE, new test file present, R1 not applied)

`pytest -q tests/unit/test_t_aud_978_resolution_cam_bands.py` -> `5 failed in 0.51s`:
```
FAILED ...::test_cam_fault_survives_inside_wiki_band[maf_idle_o2]
FAILED ...::test_cam_fault_survives_inside_wiki_band[maf_idle_lambda]
FAILED ...::test_cam_fault_survives_inside_wiki_band[maf_high_o2]
FAILED ...::test_cam_fault_survives_inside_wiki_band[map_idle_lambda]
FAILED ...::test_cam_fault_survives_inside_wiki_band[advanced_high_o2]
E       AssertionError: CAM_TIMING_RETARDED_MAF inside the GASWIKI-06B band should survive, got []   (x3)
E       AssertionError: CAM_TIMING_RETARDED_MAP inside the GASWIKI-06B band should survive, got []
E       AssertionError: CAM_TIMING_ADVANCED inside the GASWIKI-06B band should survive, got []
```
Mutant (after the edit, `git stash` of `resolution.py` only, then `git stash pop`): `5 failed in 0.48s`.

## VERIFICATION GATE

Run from `C:/4DApp/repo` after commit `826cd9b8`:
1. `5 passed in 0.48s` (expected `5 passed`; base was `no tests ran`) — PASS
2. `384 passed, 1 skipped, 4 deselected in 35.41s` (expected the same; base `379 passed, 1 skipped, 4 deselected`; no `failed`, no `error`) — PASS
3. five lines, 352, 353, 354, 376, 392, each the R1 new comparison with `; T-AUD-978` — PASS
4. only `?? apps/wired/audit_tasks/progress_notes/T-AUD-978.md` before the last commit (the note, committed next) — PASS
- P1 pin: `grep -c "2500" labs/gaslab/gaslab/resolution.py` -> `39` (no R1 line touches 2500).
- py_compile: OK. `py -m ruff check` (both files): `All checks passed!`. `ruff --select S resolution.py`: `All checks passed!`.
- pyright 1.1.410 (both files): `0 errors, 0 warnings, 0 informations`.
- Import sanity: `sys.path[:0]=['.','apps/ui']; from wired import diagnose` -> `import ok`.
- Baseline `audit/tools/baseline.sh`, `isolation.py`: NOT RUN; the task's Verification does not name them and the diff touches only gaslab (gaslab suite run in full above).
- Anti-orphan: no new name (five literals and one test file).

Verdict: CLEAN.

## CODE REVIEW

- Scope: the diff of `resolution.py` is five lines, exactly the R1 table; comments kept, `; T-AUD-978` appended. No other comparison changed. New test file only. Ontology, wiki and claim registers untouched (out of scope).
- Provenance: every new literal sits on a line with its `# wiki: GASWIKI-06B §...` citation. No new domain number.
- Boundaries: no cross-lab import. Tests: no network, pure unit.
- Tests: five parametrised cases, one per R1 line, each red on BASE and on the R1 mutant, green after.
- Findings: none blocking. Note only: stale λ≈0.755 docstring on `_cam_map_idle` (actual 0.8383), out of scope.

Verdict: CLEAN.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action -> finish | 2026-12-15T20:10:44Z | 2026-12-15T20:15:52Z | 5 | ABSENT |

Minutes computed with `date -d` arithmetic. Under the 30 min expectation; stop rule 60 min not reached.
