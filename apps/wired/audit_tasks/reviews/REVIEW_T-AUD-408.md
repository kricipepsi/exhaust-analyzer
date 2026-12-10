# REVIEW T-AUD-408 (MW-007 O2 edge by decoded cylinder count; Cowork 2026-12-10)

**Verdict: ACCEPT, score 3, t=1/1.** Opus 5.5 medium headless. Commits `7a489d93` (code, rule, tests), `a10f286b`
(register, facts), `f69a54e9` (note, result), all on `audit-T-AUD-408`. Codex second review APPROVE WITH CORRECTIONS
(`reviews/CODEX_T-AUD-408.md`), 0 of 2 adopted.

## Facts re-derived (Cowork re-ran every step)
- Diff matches R1-R5: `_o2_rise_x_cylinders` = `(o2 - 0.5) * cylinders`, None on unknown or `< 2`; `_resolve_derived`
  reads `cylinder_count_decoded` only; MW-007 `o2_rise_x_cylinders lt 21.0 GATING`, `none_present` GATING,
  description updated; two tests re-keyed; six NEW tests.
- Step 1 `1044 passed, 5 skipped`; step 2 `209 passed`; ui `138 passed`.
- Step 3 counts unchanged (84/149/7/112/75/5, P3). Step 4 vs base `20261210_162213`: `compared 314`; only CSV-120's
  MW-007 sibling 1.0 -> 0.95 (P2).
- Step 5 four `CLAIMS OK`; step 6 `OK facts`, CONFIRMED 129 -> 130, PARTLY 318 -> 317 (F0246). Tree clean.

## Codex findings
1. Missing `confidence` passes the count through `_build_metadata`: **rejected**. `vin_confidence` then defaults to
   `NONE` and the aggregator aborts with ERR-ABORT-004 (`lab_pipeline_aggregator.py:365-367`) before routing, so no
   rule sees it. Same guard as the accepted displacement path (T-AUD-393/395).
2. P0315 not in the `none_present` list: **rejected**. P0315 is crankshaft-position variation not learned, not a
   misfire code; P0316 (misfire on start-up) is listed. My prompt's "P0300-P0316" was loose wording.

## Finding outside the row -> T-AUD-409
Fact F0246 groups CK0484 with CK0514/CK0528 (MF-001/MF-005 `o2 >= 1.5`, PARTLY). The old CK0484 ruling note was the
only record of their dispute ("the code >= 1.5 % admits healthy readings near 1 %"); R7 replaced it, and F0246 now
reads CONFIRMED. Registered as T-AUD-409 so the dispute stays tracked (history: `git show 98ccc0f6:labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv`, row CK0484).
