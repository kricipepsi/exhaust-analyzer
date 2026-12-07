# T-AUD-170 — unwire the v1 KG (inline, Cowork, tier 1)

Branch `fix/T-AUD-170` from `fix/T-AUD-169` (ac36cbc4). Commit 62af25d8.

## Ruling
- Tier 1 inline (lost: lane dispatch). Every edit is a literal replacement, rehearsed whole
  (`C:/4DApp/recheck/T-AUD-170/rehearse.py`, patch `rehearsal.patch`); the lane builds of 149/169/171 matched their rehearsals.
- Split strictly into 170 (unwire), 172 (delete `fault_atlas_kg.py`, `schemas/kg.py`, KG-only tests), 173 (delete
  `config/kg/` and its JSON-text tests). KG docs go to T-AUD-150.

## Survey facts (`C:/4DApp/recheck/scratch/survey_T-AUD-170.md`, re-checked by grep)
1. The router stored `self._kg` and never read it; the aggregator built `FaultAtlasKG` only to pass it to the router.
   No `.resolve(` call in either file.
2. `ctor_scan.py`: no `LabPipelineAggregator(` call passes `kg_dir` or a positional argument (Vault/ and audit/ skipped);
   all 15 `FaultAtlasRouter(` calls pass the KG as the first positional argument.
3. The `kg` fixture in `test_fault_atlas_router.py` had no user.

## VERIFICATION GATE
- `kg_check.py`: before `LEFT 54`, after `LEFT 0`.
- ruff on the 11 files: `All checks passed!`
- comlab `449 passed` (before 449), wired `193 passed`, ui `79 passed`.
- v7 corpus vs `recheck/T-AUD-148/before.json`: `changed 0 of 314`, `family accuracy 223 of 314 (before 223)`, `gained 0 lost 0`.

## CODE REVIEW
- Behaviour: the aggregator no longer loads the 13 KG JSON files at construction; no output reads them (corpus 0 changed).
- Public API: `FaultAtlasRouter(analytics, ...)` and `LabPipelineAggregator(masks_yaml_path=..., ...)`; every in-repo
  caller was updated or already keyword-only. Out-of-tree positional callers of the old signatures would break: none known.
- Left for T-AUD-172/173: `fault_atlas_kg.py`, `schemas/kg.py`, `response.py:113` docstring, `config/kg/`, `audit/scratch`
  probes (frozen evidence, not run by any suite).

## Time
13:00-13:05 CET rehearsal and commit (t=5/1).
