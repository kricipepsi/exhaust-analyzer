# T-AUD-879 progress note

Row: T-AUD-778 D1 (twins D2, D3). Branch `audit-T-AUD-fixes-20261211`. BASE `3c6739e7`.

## Baseline (on BASE)

```
$ git status --porcelain            -> (empty)
$ git branch --show-current         -> audit-T-AUD-fixes-20261211
$ git rev-parse --short HEAD        -> 3c6739e7
Preconditions                       -> checked (no MISSING line)
Step 1  REPRO D1 metadata.fuel_delivery_type=None for vin_dna.fuel_delivery_type=GDI vs GDI (...)
Step 2  REPRO D2 metadata.engine_displacement_liters=2.0 at confidence NONE vs None (...)
Step 3  REPRO D3 request.downstream_trim_role=NONE for emissions.downstream_trim_role=SECONDARY_FUEL_TRIM vs SECONDARY_FUEL_TRIM (...)
Step 4  1269 passed, 5 skipped in 14.85s
Step 5  313 passed in 47.53s
Step 6  (after the suites) parallel-row lines only:
         M labs/comlab/registry/tools/build_corpus.py
        ?? apps/wired/audit_tasks/progress_notes/T-AUD-877.md
        ?? labs/comlab/registry/tests/test_t_aud_777_d4.py
```

## Readiness

- (a) Starting state matches: clean tree, branch and BASE as above; all three probes REPRO; suite counts equal the
  authoring counts.
- (b) The NEW test fails on BASE for the R1 reason: see `## Red gate` below.
- (c) Expected values derived from `composition.py::_build_metadata` (`:538-567`) and `composition.py:255`:
  `fuel_delivery_type=vin_dna.fuel_delivery_type` (GDI); displacement `None` when `confidence == NONE`, else the
  value (VinDNA already bounds it to (0, 10], so the producer's range rule is already met); `downstream_trim_role`
  from `emissions.downstream_trim_role` (SECONDARY_FUEL_TRIM). The test asserts exactly these values.
- (d) No contradiction prevents implementation. Two cited line numbers drifted (soft, see below).
- (e) Teach-back: the `vehicle_dna` derivation in `OrchestratorInboundRequest._metadata_from_vehicle_dna` must carry
  `fuel_delivery_type`, drop displacement at confidence NONE, and set the request's `downstream_trim_role` from the
  emissions block, as the composition producer does. The decisive check is the three probes turning NOREPRO and the
  NEW test `test_t_aud_778_d1.py` failing on BASE and passing after.

## Assumptions worked past

- Stop (a), SOFT: the task cites the block at `ingestion.py:552-571`; it is at `:566-588` on BASE
  (`grep -n "_metadata_from_vehicle_dna" labs/comlab/comlab/schemas/ingestion.py` -> 562). The task cites
  `composition.py:247` for `downstream_trim_role`; it is at `:255` (`grep -n downstream_trim_role
  apps/wired/wired/composition.py`). The content is unambiguous; I fixed the named block.
- `downstream_trim_role` uses `setdefault`, as `has_catalyst` beside it does: a top-level value the request sets
  wins (the docstring rule for `has_catalyst`). The docstring is extended to name it.

## Signatures

No signature changes. `_metadata_from_vehicle_dna(cls, data: Any) -> Any` (pydantic `mode="before"` validator)
keeps its contract; it raises `ValueError` only on the existing both-sent case.
Approach chosen: edit the one block in place. Rejected: importing `_build_metadata` (cross-package import from a
lab into `apps/wired`, forbidden by rule 5).

## Red gate

On BASE (fix absent), `cd labs/comlab && pytest -q tests/test_t_aud_778_d1.py` -> `1 failed, 1 passed`. Failure line:
`E AssertionError: assert None is not None` on `req.metadata.fuel_delivery_type` (the R1 reason: the derivation
omits `fuel_delivery_type`; the same repr shows `engine_displacement_liters=2.0` and `downstream_trim_role=NONE`).
The guard (HIGH confidence keeps 2.0) passes on BASE, as allowed.
Mutant (R1 reverted with `git stash push -- labs/comlab/comlab/schemas/ingestion.py`, then popped):
`1 failed, 1 passed` again.

## VERIFICATION GATE

```
Step 1  NOREPRO D1 metadata.fuel_delivery_type=GDI
Step 2  NOREPRO D2 metadata.engine_displacement_liters=None at confidence NONE
Step 3  NOREPRO D3 request.downstream_trim_role=SECONDARY_FUEL_TRIM
Step 4  1273 passed, 5 skipped in 13.87s   (1269 base + 2 T-AUD-877 committed test_t_aud_777_d4.py + 2 this row;
                                            --collect-only of those two files -> 4 tests collected)
Step 5  313 passed in 45.82s               (no change: this row adds no wired test)
Step 6  after commit 1: only parallel-row lines + this note (apps/ui/app.py, apps/ui/tests/test_t_aud_780_d2.py,
        progress_notes/T-AUD-883.md, T-AUD-883.blocker.json)
py_compile: ok. ruff check: All checks passed. pyright: 0 errors, 0 warnings.
ruff --select S: 5 x S101 (`assert`) in the NEW test only; the neighbour tests/test_t_aud_778_d4.py gives the
same S101 (`Found 1 error`): the pytest convention of this suite, not a defect.
Import sanity (deployed layout): `import ok`. isolation.py: `violations: 0`.
No failing pre-existing test, so no R3 re-pin.
```
Verdict: CLEAN.

## CODE REVIEW

- Scope: the diff touches only the `_metadata_from_vehicle_dna` block and its docstring, plus the NEW test.
  `composition.py` is unchanged. No probe edited.
- Contracts: `fuel_delivery_type` names its consumer (`registry/integration_shim.py:1432` reads
  `metadata.fuel_delivery_type`); `downstream_trim_role` names the consumer `composition.py:256` already names.
  No new field, key or enum value (anti-orphan: nothing new to orphan).
- Provenance: no new numeric literal. No new domain number.
- Boundaries: no cross-lab import.
- Rules copied from `_build_metadata`: confidence NONE -> displacement `None` (the producer's (0, 10] range rule is
  already enforced by `VinDNA.engine_displacement_liters: Field(gt=0, le=10.0)`); fuel type carried as decoded;
  trim role from emissions.
Findings: none blocking. Soft SCOPE/(a) finding: cited line numbers drifted (see Assumptions).

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to finish line | 2026-12-15T15:23:37Z | 2026-12-15T15:27:38Z | 4 (computed: `4 min 1 s`) | ABSENT |
