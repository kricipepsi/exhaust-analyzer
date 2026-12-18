# T-AUD-717 progress note — ERR-CONTRACT-003 tested and listed in HLD/PRD

Branch `agy/T-AUD-717` (worktree of `C:/4DApp/repo`; Cowork promotes into `audit-T-AUD-fixes-20261211`). BASE `0541d451`.

## Baseline (First action, Preconditions, Verification on BASE)

```
$ git status --porcelain; git branch --show-current; git rev-parse --short HEAD
(clean)
agy/T-AUD-717
0541d451

$ Preconditions
checked

$ PYTHONPATH check
C:\4DApp\.agy\T-AUD-717\labs\comlab\comlab\__init__.py

$ Verification on BASE
# 1. grep -c 'ERR-CONTRACT-003' labs/comlab/docs/COMLab_HLD.md labs/comlab/docs/COMLab_PRD.md
labs/comlab/docs/COMLab_HLD.md:0
labs/comlab/docs/COMLab_PRD.md:0
# 2. (cd labs/comlab && PYTHONDONTWRITEBYTECODE=1 $PY -m pytest -p no:cacheprovider -q)
1293 passed, 5 skipped in 10.76s
# 3. git status --porcelain
(empty)

$ Probe audit/recheck_20261213/probes_D2/F-D2-12.py (recorded per R1; not a gate)
vehicle_dna path: ERR-CONTRACT-002 raised: True | ERR-CONTRACT-003 raised: True
ERR-CONTRACT-002 raised: False
ERR-CONTRACT-003 raised: False
metadata path (report probes): 002 raised: False | 003 raised: False
composition sends: ['composition.py:247: metadata=metadata,']
comlab tests naming ERR-CONTRACT-003: []
HLD/PRD that name ERR-CONTRACT-003: []
RESULT: PARTLY: reachable through vehicle_dna; not through metadata (the shape the composition sends); no test names 003; HLD/PRD taxonomy omits 003
```

## Readiness

- (a) Starting state matches task: clean worktree on `agy/T-AUD-717` (expected per lane rules), BASE `0541d451`, preconditions print `checked`, HLD/PRD `grep -c 'ERR-CONTRACT-003'` is `0`/`0`, and base `labs/comlab` pytest is `1293 passed, 5 skipped`.
- (b) Verification step 1 (`grep -c 'ERR-CONTRACT-003'` on HLD and PRD) fails on BASE (`0` and `0`, needs `>= 1` and `>= 2`). For the NEW unit test, R1 explicitly forbids changing `ingestion.py` because `EmissionsConfiguration._downstream_trim_role_implies_sensor` already raises `ERR-CONTRACT-003` on BASE; R2 therefore proves the decisive test via an in-memory mutant that deletes the validator's raise and confirms the decisive case fails.
- (c) Independently derived expected values from `labs/comlab/comlab/schemas/ingestion.py:67-78` and `vocabulary.py:183-198`: `DownstreamTrimRole` has non-`NONE` members `CATALYST_MONITOR_ONLY` and `SECONDARY_FUEL_TRIM`; pairing either with `downstream_o2_present=False` raises `ValidationError` containing `ERR-CONTRACT-003`, whereas `NONE` with `False` (and non-`NONE` with `True`) validates cleanly. Matches R2.
- (d) No contradiction or missing decision prevents implementation: R1 names exact doc anchors (`COMLab_HLD.md` near `:247-248`, `COMLab_PRD.md` near `:250` and `:412`) and exact wording; R2 specifies the new test file and mutant check.
- (e) Teach-back: document `ERR-CONTRACT-003` (including its `vehicle_dna`-only reachability vs `metadata`) in `COMLab_HLD.md` and both `COMLab_PRD.md` error tables without changing production code, and add `test_t_aud_717_err_contract_003.py` covering `EmissionsConfiguration`'s `ERR-CONTRACT-003` raise and `NONE`/`False` guard. The decisive checks are `grep -c 'ERR-CONTRACT-003'` returning `>= 1` (HLD) and `>= 2` (PRD), the new tests passing in the full `labs/comlab` suite, and the mutant (removing the validator raise) failing the decisive test.

## Assumptions worked past

- Success criterion 2 uses the generic template phrasing ("The decisive NEW test fails on BASE"), whereas R1 explicitly states "Do not change the code" and R2 specifies a mutant check to prove the decisive test. We satisfy R1+R2 by verifying the mutant fails the decisive test and recording that Verification step 1 (`grep -c`) fails on BASE (`0`/`0`).
- Lane rule (`T-AUD-717.go.txt`) forbids writing outside the worktree and forbids `git commit`; the mutant check runs in memory (no scratch file on disk) and commits are left to Cowork.

## Signatures

No production code or signature changes (R1: "Do not change the code").
Existing validator under test: `EmissionsConfiguration._downstream_trim_role_implies_sensor(self) -> EmissionsConfiguration` in `labs/comlab/comlab/schemas/ingestion.py:68`, raising `ValueError` (wrapped by Pydantic v2 as `ValidationError`) containing `ERR-CONTRACT-003` when `self.downstream_trim_role != DownstreamTrimRole.NONE and not self.downstream_o2_present`.
Approach chosen: add `ERR-CONTRACT-003` to HLD §4.1 step 1 and both PRD §4.2 / §6.2 error tables with the R1 wording, plus unit tests in `labs/comlab/tests/unit/test_t_aud_717_err_contract_003.py`. Rejected: changing `composition.py` or `ingestion.py` (forbidden by R1).

## Mutant check (in memory)

Deleted the `if self.downstream_trim_role != DownstreamTrimRole.NONE and not self.downstream_o2_present: raise ValueError(...)` block in an in-memory copy of `labs/comlab/comlab/schemas/ingestion.py`, bound `sys.modules["comlab.schemas.ingestion"]`, and ran `pytest -p no:cacheprovider -q labs/comlab/tests/unit/test_t_aud_717_err_contract_003.py`:

```
FAILED labs\comlab\tests\unit\test_t_aud_717_err_contract_003.py::test_non_none_downstream_trim_role_without_sensor_raises_err_contract_003[CATALYST_MONITOR_ONLY]
FAILED labs\comlab\tests\unit\test_t_aud_717_err_contract_003.py::test_non_none_downstream_trim_role_without_sensor_raises_err_contract_003[SECONDARY_FUEL_TRIM]
2 failed, 3 passed in 0.45s
MUTANT_EXIT_CODE: 1
```

Both decisive cases failed (`Failed: DID NOT RAISE ValidationError`); all 3 guard cases passed.

## Probe after edits (recorded per R1; not a gate)

```
$ C:/4DApp/.venv/Scripts/python.exe audit/recheck_20261213/probes_D2/F-D2-12.py
vehicle_dna path: ERR-CONTRACT-002 raised: True | ERR-CONTRACT-003 raised: True
ERR-CONTRACT-002 raised: False
ERR-CONTRACT-003 raised: False
metadata path (report probes): 002 raised: False | 003 raised: False
composition sends: ['composition.py:247: metadata=metadata,']
comlab tests naming ERR-CONTRACT-003: ['labs/comlab/tests/unit/test_t_aud_717_err_contract_003.py']
HLD/PRD that name ERR-CONTRACT-003: ['COMLab_HLD.md', 'COMLab_PRD.md']
RESULT: PARTLY: reachable through vehicle_dna; not through metadata (the shape the composition sends); no test names 003; HLD/PRD taxonomy omits 003
```

## VERIFICATION GATE

```
# 1. grep -c 'ERR-CONTRACT-003' labs/comlab/docs/COMLab_HLD.md labs/comlab/docs/COMLab_PRD.md
labs/comlab/docs/COMLab_HLD.md:1
labs/comlab/docs/COMLab_PRD.md:2
# 2. (cd labs/comlab && PYTHONDONTWRITEBYTECODE=1 $PY -m pytest -p no:cacheprovider -q)
1298 passed, 5 skipped in 10.69s   (base 1293 + 5 new tests)
# 3. git status --porcelain (before RESULT write)
 M labs/comlab/docs/COMLab_HLD.md
 M labs/comlab/docs/COMLab_PRD.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-717.md
?? labs/comlab/tests/unit/test_t_aud_717_err_contract_003.py
scoped pytest (test_t_aud_717_err_contract_003.py): 5 passed in 0.47s
py_compile test_t_aud_717_err_contract_003.py: rc=0
ruff check test_t_aud_717_err_contract_003.py: All checks passed! (rc=0)
ruff check --select S test_t_aud_717_err_contract_003.py: 5 x S101 (assert), standard pytest convention
pyright (1.1.410, venv interpreter) test_t_aud_717_err_contract_003.py: 0 errors, 0 warnings, 0 informations
import sanity (deployed layout): from wired import diagnose -> diagnose_ok: True
isolation.py: violations: 1 (<= 4; pre-existing comlab -> dtclab.schemas.vocabulary in registry/tests/test_t_aud_775_d8.py:5)
```

No `failed` or `error` in any Verification step. Previous decisive failure (`ERR-CONTRACT-003` absent from HLD/PRD: `0`/`0`; no comlab test naming `ERR-CONTRACT-003`) is absent.
`baseline.sh`: NOT RUN (Verification names only the `labs/comlab` suite, which ran in full above).

## CODE REVIEW

- Scope: edits strictly within `### Files to touch ###` — `COMLab_HLD.md` (+5/-2 lines at §4.1 step 1), `COMLab_PRD.md` (+2 lines across §4.2 and §6.2 tables), new `test_t_aud_717_err_contract_003.py`, progress note, and RESULT. No production code changed (R1). No R3 re-pins needed.
- Contracts: no new payload field or schema change; existing `ERR-CONTRACT-003` validator documented accurately as `vehicle_dna`-only (`metadata` shape cannot carry sensor flags).
- Provenance: no new numeric literals or domain numbers.
- Boundaries: no cross-lab imports; test imports only `comlab.schemas.ingestion`, `comlab.schemas.vocabulary`, `pydantic`, and `pytest`.
- Anti-orphan: no new symbol, field, or enum value introduced.
- Tests: no network, pure unit tests exercising `EmissionsConfiguration` directly; mutant check proves decisive cases fail when the validator raise is removed.
Verdict: CLEAN.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to finish line | 2026-12-18T19:02:40Z | 2026-12-18T19:05:10Z | 2.5 | ABSENT |
