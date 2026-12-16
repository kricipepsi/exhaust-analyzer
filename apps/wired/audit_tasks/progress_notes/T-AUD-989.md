# T-AUD-989 progress note — ring route on the 963-Q12 idle->2500 rise

Branch `audit-T-AUD-fixes-20261211`. BASE `611b4fa2` (one task-authoring commit on top of `6cad332a`;
`git diff --stat 6cad332a HEAD -- labs/gaslab` is empty, so the base pins of the task still apply).

## Baseline (First action, Preconditions, Verification on BASE)

```
$ git status --porcelain && git branch --show-current && git rev-parse --short HEAD
audit-T-AUD-fixes-20261211
611b4fa2
$ Preconditions
1            (no MISSING line, no EXISTS line)
$ Verification on BASE
# 1. no tests ran in 0.30s          (file absent)
# 2. 561 passed, 1 skipped, 4 deselected in 35.31s
# 3. 322 passed in 37.14s
# 4. 0
# 5. (empty)
```

Pinned values P1-P5 print as the task states (`sed`/`grep` commands of the Pinned values table).
Base classify/rank of every R4 case, from `C:/4DApp/recheck/scratch/fam989/pins_sim.py labs/gaslab`:
a, b, c, d1, d2, i, g1, g2 UNCLASSIFIED; e WORN_PISTON_RINGS; f, f2 WORN_ENGINE; g3 WORN_PISTON_RINGS. All equal the
task's `base` column. Case i high reading is INVALID.

## Readiness

- (a) Starting state matches: clean tree, branch `audit-T-AUD-fixes-20261211`, BASE `611b4fa2`, preconditions print
  `1` and no MISSING/EXISTS line, base suites 561/1/4 and 322 (P6).
- (b) The new tests a, b and f2 fail on BASE for the intended reason: the ring arm needs `reading_high.hc > 300`,
  `co > 0.5` and `lchem_high < 0.99`, so a 180 ppm / 0.30 % / λ 0.998 rise is UNCLASSIFIED (a, b) or WORN_ENGINE (f2).
- (c) Expected values derived by hand from R2: a: idle 120 in 100-150 and < 150, high VALID, 180 > 120, 0.30 > 0.06,
  λ 0.9984 in 0.98-1.03, trim None -> rings. c: trim 0.0 > -12 fails the new arm; the old arm fails on hc 180 <= 300
  -> not rings. f: trim None and idle hc 150 is not < 150 -> falls to WORN_ENGINE (150-300, 200, CO rises, λ 1.007).
  f2: trim -14 lifts the `< 150` rule; rise and λ hold -> rings (ring arm precedes WORN_ENGINE). Matches the R4 table.
- (d) No contradiction: R2 gives every term; R3 keeps the edit in the ring arm; the arm is reached for case a
  (Cowork's `sim/gaslab/resolution.py` holds the same disjunct). No missing decision.
- (e) Teach-back: add a second disjunct to the WORN_PISTON_RINGS arm of `apply_differentiators` that routes a VALID
  idle->2500 HC and CO rise at λ 0.98-1.03 with trim <= -12 % (or no trim and idle HC < 150) to rings, leaving the old
  disjunct and the ontology edge unchanged. The decisive check is the new test file: a, b, f2 turn green, c, d1, d2,
  f, i, g1, g2 stay off rings, e and g3 stay rings, and `rank_candidates` agrees with `classify`.

## Assumptions worked past

- BASE is `611b4fa2`, not `6cad332a`; the only commit between them touches no gaslab file (command above).
- Case f2 expected value is WORN_PISTON_RINGS from `classify` and `rank_candidates`; I assert the signature only.

## Signatures

No signature changes. `apply_differentiators(candidates, reading, dna, ontology, engine_state=None,
reading_high=None, fuel_trim=None) -> list[str]` is unchanged; the edit is a boolean disjunct in one `elif`.
Approach chosen: an `or (...)` disjunct in the existing ring `elif` (R2). Rejected: widen the ontology edge (R1).

## Red gate (new test on BASE, before the resolution.py edit)

```
$ (cd labs/gaslab && pytest -q tests/unit/test_t_aud_989_ring_route.py)
FAILED ...::test_rise_routes_to_rings[a]
FAILED ...::test_rise_routes_to_rings[b]
FAILED ...::test_rise_routes_to_rings[f2]
3 failed, 14 passed in 0.63s
```
The test count is n = 17 (a, b, e, f2 rings; c, d1, d2 not rings; f; i; g1-g3; h for a, b, e, f, f2).

## Mutants (in memory)

Harness `C:/4DApp/recheck/scratch/t989/mutants.py`: rewrites one term of the new disjunct in the source text, execs it
into a fresh module, binds `rule_engine.apply_differentiators` to it, and runs the test file with `pytest.main`.
A first harness run passed `-p no:terminal` with `-q` and collected no test (usage error); fixed, and each run
now prints its exit code and the count of tests run.

```
MUTANT drop new condition: rc 1, ran 17, failed [a, b, f2]
MUTANT drop trim gate: rc 1, ran 17, failed [c]
MUTANT drop HC rise: rc 1, ran 17, failed [d1]
MUTANT drop CO rise: rc 1, ran 17, failed [d2]
MUTANT drop < 150 rule: rc 1, ran 17, failed [f]
MUTANT drop validity check: rc 1, ran 17, failed [i]
```
Each mutant is killed by the case R4 names.

## VERIFICATION GATE

```
# 1. 17 passed in 0.41s
# 2. 578 passed, 1 skipped, 4 deselected in 33.62s      (561 + 17)
# 3. 322 passed in 32.02s
# 4. 4
# 5.  M labs/gaslab/gaslab/resolution.py
#    ?? apps/wired/audit_tasks/progress_notes/T-AUD-989.md
#    ?? labs/gaslab/tests/unit/test_t_aud_989_ring_route.py
#    (RESULT written after this run; then all four paths)
py_compile resolution.py: ok
ruff check resolution.py + test: All checks passed
ruff --select S resolution.py: All checks passed; test file: 7 x S101 (assert), the suite convention
  (test_t_aud_988_gdi_carbon.py: 10 x S101)
pyright (1.1.410, venv interpreter) both files: 0 errors, 0 warnings, 0 informations
import sanity (deployed layout): from wired import diagnose -> ok
isolation.py: violations: 1 (<= 4)
```
No `failed` or `error` in any step. Previous decisive failure (a, b, f2 off rings) is absent.
baseline.sh: NOT RUN (the task's Verification names the gaslab and apps/wired suites; both ran in full above).

## CODE REVIEW

- Scope: one hunk, +10 lines, inside the WORN_PISTON_RINGS `elif` of `apply_differentiators` (`git diff --stat`).
  No edit to `ranking.py`, `rule_engine.py` or the ontology. Old disjunct unchanged (case e still rings).
- Provenance: every new literal (100, 150, 0.98, 1.03, -12.0) and each rise term carries a `# wiki:` or `# vocab:`
  comment. The 100/150 line reuses the existing idle line and its citation. The validity line has no literal.
- Anti-orphan: no new name, field or function.
- Boundaries: no new import (`sample_validity`, `SampleValidity` already imported at `resolution.py:19,21`).
- Order: the new disjunct sits in the ring arm, before WORN_ENGINE, so f2 (trim -14) moves to rings by the trim column,
  as R4 requires; f (no trim) stays WORN_ENGINE by the `< 150` rule.
- Tests: no network, real ontology, `classify` and `rank_candidates` both exercised (h).
Verdict: CLEAN.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to finish line | 2026-12-16T11:54:46Z | 2026-12-16T11:59:54Z | 5.1 | ABSENT |
