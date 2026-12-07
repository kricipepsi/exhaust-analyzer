# T-AUD-150 — v1 comments and docstrings (docs 1/9, inline, Cowork, tier 1)

Branch `fix/T-AUD-150` from `fix/T-AUD-173`. Commit 45c4c06f.

## Rulings
- Split strictly 2026-12-07 into 150 and 175-182 (survey `C:/4DApp/recheck/scratch/survey_T-AUD-150.md`: 80 live files,
  294 lines). Live documents only: research/, planning/, handoffs, reports, eval runs, task packs, audit/, Vault/ stay as
  history. ADRs are marked superseded (T-AUD-178), not rewritten. Lost: rewrite history.
- `execute_triage_loop` was deleted in T-AUD-163 (git log -S), so the ten OBD fields (and DNA `air_metering_strategy`:
  the delta engine reads its own SecondOperatingPointFrame field) have no reader. Comments now say so; removal or v2
  wiring is T-AUD-183 (code row). Lost: edit the comments to name a reader that does not exist.
- `test_t_aud_4p_fields_have_readers.py` pinned the old phrase "v1 loop only" (T-AUD-4p ruling, superseded by the
  operator's "retire v1 path"); it now pins "no reader since the v1 loop retirement".
- `capture_upstream_evidence.py` (T-FL-2 tool, no caller; default registry and run results deleted): docstring marks it
  retired. Lost: delete it (it is the record of its report) or re-point it (v2 rules differ in format).
- vinlab `extract_tecdoc_1q2019.py` hits are false ("Multi-stage Carburettor"); `v3/` and `test_resolution_diff.py` hold run data.

## VERIFICATION GATE
- grep over the 6 files for execute_triage_loop|use_v2_registry|KG enrichment|global_fault_registry: 1 line left,
  ingestion.py:337, which names the retired loop on purpose.
- ruff clean; comlab 376, registry 558 passed 5 skipped, wired 193 (after the 4p test update; 1 failed before it),
  ui 79. Text only: no corpus run.

## Time
ABSENT: the times first written here were typed, not read from the clock (session clock 12:55-13:34 CET for 170-150 together).

## Correction 1 (Codex gpt-6.2-sol, APPROVE WITH CORRECTIONS)
All 4 Low upheld (claims beyond the evidence): 4p module docstring; ingestion "never changed a verdict" sentence removed; delta_engine boost wording; capture tool "default invocation fails". wired 193, comlab 376, ruff clean.
