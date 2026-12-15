# Result

## Status
completed

## Summary
`OrchestratorInboundRequest._metadata_from_vehicle_dna` (the `vehicle_dna` derivation) now mirrors
`composition.py::_build_metadata` for the three fields of T-AUD-778 D1/D2/D3: it carries `fuel_delivery_type` (D1),
sends `engine_displacement_liters=None` when the decode confidence is NONE (D2, T-AUD-393 rule), and sets the
request's `downstream_trim_role` from `vin_dna.emissions` with `setdefault`, as `has_catalyst` beside it (D3). The three
probes turned REPRO -> NOREPRO. NEW regression test `labs/comlab/tests/test_t_aud_778_d1.py` (2 tests).

## Files changed
- `repo/labs/comlab/comlab/schemas/ingestion.py` (MODIFY; +7/-3, the one block and its docstring) — commit 1
- `repo/labs/comlab/tests/test_t_aud_778_d1.py` (CREATE) — commit 1
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-879.md` (CREATE) — commit 2
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-879.md` (CREATE) — commit 2

No R3 re-pin.

## Commands executed
- First action: `git status --porcelain` (empty), `git branch --show-current`, `git rev-parse --short HEAD` -> BASE `3c6739e7`.
- Preconditions loop -> `checked`.
- Verification steps 1-6 on BASE and after (outputs below and in the note).
- Red gate and mutant: `pytest -q tests/test_t_aud_778_d1.py` on BASE and with R1 stashed.
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath ...` on both .py files.
- Import sanity `from wired import diagnose` (deployed layout); `audit/tools/isolation.py`.

## Validation evidence
| step | base | after |
|---|---|---|
| 1 | `REPRO D1 metadata.fuel_delivery_type=None ...` | `NOREPRO D1 metadata.fuel_delivery_type=GDI` |
| 2 | `REPRO D2 metadata.engine_displacement_liters=2.0 at confidence NONE ...` | `NOREPRO D2 metadata.engine_displacement_liters=None at confidence NONE` |
| 3 | `REPRO D3 request.downstream_trim_role=NONE ...` | `NOREPRO D3 request.downstream_trim_role=SECONDARY_FUEL_TRIM` |
| 4 | `1269 passed, 5 skipped` | `1273 passed, 5 skipped` = 1269 + 2 (T-AUD-877's committed `registry/tests/test_t_aud_777_d4.py`) + 2 (this row); `--collect-only` of those two files -> `4 tests collected` |
| 5 | `313 passed` | `313 passed` (this row adds no wired test) |
| 6 | empty | after commit 1: only parallel-row lines and this row's note (see below) |

Red gate on BASE: `1 failed, 1 passed`; failure `E AssertionError: assert None is not None` on
`req.metadata.fuel_delivery_type`. Mutant (R1 reverted): `1 failed, 1 passed` (decisive fails, guard passes).
Previous decisive failure absent after the fix: the decisive test passes and all three probes print NOREPRO.
ruff: `All checks passed!`; pyright: `0 errors, 0 warnings, 0 informations`; ruff S: 5 x S101 (`assert`) in the
pytest test only, same as neighbour `tests/test_t_aud_778_d4.py`. Import sanity `import ok`; isolation `violations: 0`.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | Verification steps 1-6 as in the table above |
| 2 | MET | Red gate on BASE: decisive test fails on `fuel_delivery_type` None (R1 reason); guard passes on BASE |
| 3 | MET | `git show --stat 1fb16b5e`: only `ingestion.py` and `test_t_aud_778_d1.py`; commit 2 only the note and this RESULT |

## Decisions the task did not specify
- `downstream_trim_role` uses `out.setdefault(...)`, so a top-level value set by the request wins, the same rule as
  `has_catalyst` beside it; the docstring now names it. Reason: match the block's existing pattern.
- Displacement: only the confidence rule was added. The producer's (0, 10] range rule is already enforced by
  `VinDNA.engine_displacement_liters: Field(gt=0, le=10.0)`, so copying it would be dead code.
- Soft (a) finding: the task cites the block at `ingestion.py:552-571` (it is at `:566-588` on BASE) and
  `composition.py:247` (the trim-role line is `:255`). Content unambiguous; recorded in the note.

## Pre-existing changes preserved
Parallel-row files seen and left alone: `labs/comlab/registry/tools/build_corpus.py`,
`labs/comlab/registry/tests/test_t_aud_777_d4.py`, `progress_notes/T-AUD-877.md` (T-AUD-877, since committed);
`apps/ui/app.py`, `apps/ui/tests/test_t_aud_780_d2.py` (T-AUD-883, since committed);
`progress_notes/T-AUD-883.md`, `progress_notes/T-AUD-883.blocker.json` (T-AUD-883, untracked at my finish).

## Rollback
`git -C repo revert <commit 2> 1fb16b5e` on `audit-T-AUD-fixes-20261211`.

## Remaining risks or uncertainties
- A `vehicle_dna` request now sends `fuel_delivery_type` and the emissions trim role downstream where before it sent
  `None`/`NONE`; consumers (`integration_shim._hardware_gate`, perception_contradiction) now act on them, as on the
  composition path. The full comlab and wired suites stay green.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 3c6739e7..HEAD   (before commit 2)
1fb16b5e fix(T-AUD-879): vehicle_dna derivation mirrors _build_metadata (T-AUD-778 D1, D2, D3)
1bedc6e7 fix(T-AUD-883): gate Advanced expander fields on the channel they are sent under (T-AUD-780 D2)
1a605076 T-AUD-877 accepted
890e9e60 docs(T-AUD-877): progress note and RESULT
ee93ad55 fix(T-AUD-877): NEW- placeholder rows carry no named-fault expectation (T-AUD-777 D4)
```
Commit 2 is `docs(T-AUD-879): progress note and RESULT`, on the same branch. The other commits are parallel rows'.
