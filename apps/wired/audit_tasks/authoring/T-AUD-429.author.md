# T-AUD-429 — authoring sidecar (Windows Cowork, 2026-12-10)

Input: the 12 CONTRADICTED VINLab facts of T-AUD-415 (`wikiaudit/RULINGS.csv`, row T-AUD-415) and the same-file gaps
measured in `local_ruling/EVIDENCE_T-AUD-415.md`. Tier 2 code row: no survey, `Plan: NONE`; review re-runs the
Verification and a second model reviews the result. Runs on Opus 5.5 medium (operator 2026-12-10: tier 2 on Opus for
this session only, no standing change).

### Verified context ###
1. P1 values: `infer_cylinder` probe on `fix/T-AUD-429` 2026-12-10 (`$PY -c` over 15 codes): M73B54 → 8 V8, VK56DE → 6
   V6, G6BA → 6 I6, B8444S → 8 I8, 2JZGE → 6 V6 disp_fallback, KLZE → 4 I4, H4BT → 3 I3 disp_fallback.
2. Baselines (2026-12-10, `fix/T-AUD-429` at 0c5210e4): VINLab `420 passed, 8 skipped`, DNALab `27 passed`, wired
   `209 passed`; ruff on the three files `All checks passed!`.
3. Tests that pin old values: test_cylinder_heuristic.py `test_disp_fallback_1_0l` (1.0 → 3), `test_disp_fallback_5_5l`
   (5.5 → 12), `test_nissan_tb_turbo`, `test_dacia_renault_i3` (H5F → 3); test_decoder.py `TestHeuristicBanks`
   Aston Martin (→ 12). Grep over vinlab, dnalab, wired tests for `I3`, `V12`, `== 3`, `== 12`, `disp_fallback`.
   `test_vref_banks_induction.py` AZQ (Skoda 1198 cc → 3) stays green through R8; `test_seat_dispatches_vw_audi`
   (CGPA 1.2 → 3) stays green through R8.
4. Of the 21 new cases, 3 pass on the old module (N20B20 → 4, G4KC → 4, 0.7 L → 3); derived by hand from the code.
5. Toyota family regex `^(\d?[A-Z]{1,3})` reads `2JZGE` as `JZG`: hyphen-less codes miss the table (probe, item 1).
6. `_induction` returns TURBOCHARGED for any `I3` layout: B38 (R2) and VW 1.2 (R8) keep their current induction.

### Rulings and the tradeoff that lost ###
- **Fallback follows the TecDoc majority per band** with a VW group 1.2 L exception. Lost: the ruling's first fix
  value (all <= 1.2 L → 4), which breaks the VW 1.2 R3 family (20 x 3 vs 11 x 4) and kei/Smart engines (<= 0.8 L,
  88 x 3).
- **> 5.0 L → V8** although an Aston Martin test VIN is a V12. Lost: a per-brand exotic table (new code for a brand
  outside the major-brand scope, operator 2026-11-07).
- **One row** for all fixes in one module with one pass line (21 cases). Lost: per-brand rows (strict split applies to
  independent deliverables; these share one file and one test).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | before: `420 passed, 8 skipped` (after: +21 → 441) |
| step 1 (R11 +21) | SIMULATED | `C:/4DApp/recheck/T-AUD-429/test_sim_429.py` (the 21 R11 cases) on the unmodified module: `18 failed, 3 passed` — 21 items, R12 split confirmed |
| step 2 | RAN | `27 passed`, `209 passed` |
| step 3 | RAN | ruff `All checks passed!` before the edit |

### Exclusivity ###
No other implementer runs. Cowork edits only `C:/4DApp/external_research/` (prompts) meanwhile.

### Progress hook ###
T-AUD-429: VINLab cylinder heuristic matches TecDoc counts (21 cases).

### Cold read ###
cold read 2026-12-10: skipped, plan-gated (tier 2, new spec, no contradiction grep hit).

### Correction history ###
- 2026-12-10 (review): R12 should read "3 of the 4 corrected heuristic tests" (H4BT 0.9 L already gave 3 I3 through
  the old <= 1.2 L fallback): red gate 22, not 23. B34, upheld; no task-file change needed after acceptance.
