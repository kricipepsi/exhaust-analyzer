# T-AUD-329 — authoring sidecar (Windows Cowork, 2026-12-09)

Input: PROGRESS row T-AUD-329 (operator decision on CK0248, `wikiaudit/DISPUTE_DECISIONS.md`). Tier 3 (a new input
and new guard logic). Survey by Cowork (below); `Plan: NONE` (every value and edit set by R1-R5). Second-model review
after the build.

### Verified context ###
1. Gate today (`nl -ba labs/comlab/registry/integration_shim.py | sed -n 743,748p`, 2026-12-09): `is_port = pressure
   < 1000.0`; `pressure_drop = (pressure < 280.0) if is_port else (pressure < 12000.0)`; fires with `w_lambda > 1.05`.
2. No desired-pressure input exists: `grep -rn "fuel_rail_pressure" --include=*.py` lists only
   `fuel_rail_pressure_load_kpa` (ingestion.py:400, composition.py:125/624, integration_shim.py:330/734,
   ui_payload.py:677/1230, app.py:130/742/895, load_corpus.py:195/247) and tests.
3. v7 corpus: 8 cases carry `fuel_rail_pressure_load_kpa` (era3_015 15745.4, CSV-113 343.1, CSV-114 352.1, EXP-N011
   322.0, EXP-N029 350.6, REAL-004 371.1, case_003 369.4, case_016 342.7); all have `wideband_lambda_wot` 0.824-0.879,
   so none reaches the branch (`csv.DictReader` over `apps/wired/v7/data/cases_petrol_v7.csv`). No column names
   `desired` or `commanded`.
4. Baselines on `audit-T-AUD-328` 08d3bbf7: comlab `registry tests` 980 passed, 5 skipped; `pytest apps/wired` 249
   passed (249 collected, 49 under v7/tests); `apps/ui` 136 passed.
5. Tests pinning the old edges: `test_c5_lean_root_cause.py::test_c5_each_emit_path` (250.0 port, 11000.0 direct) and
   `test_c4_signal_commit.py::test_c4_c5_collision_c5_wins_on_bias` (250.0). `test_t_aud_4s_raw_obd_ranges.py::
   test_ranges_equal_the_ui_form` asserts the range dict equals `_UI_RANGES`, so the new key must be added there.
   `test_c5_none_column_paths` (pressure None) and `test_c5_egr_healthy_row_emits_nothing` (lambda 0.85) hold.
6. Arithmetic for R4/R5: 0.75 × 400 = 300 (250 < 300 fires; 299 fires; 300 and 310 do not); 0.75 × 15000 = 11250
   (11000 fires); 0.75 × 300 = 225 (270 does not; the old `< 280` fired).

### Rulings and the tradeoff that lost ###
- **R1 relative gate, no fallback.** Lost: `< 241 kPa gauge` (S037 low end of port demand) as a fallback without a
  desired value; it needs a port/direct split no input states, and an unknown is not a fault.
- **R3 gauge basis.** Both readings in kPa gauge, so the ratio compares like with like. Lost: absolute kPa (mixes
  with a gauge reading and skews the ratio by one atmosphere).
- **One row:** the new input has a single consumer (the gate) and one pass line. Lost: splitting the input from the
  gate (an input with no consumer does not ship).
- **Routing:** tier 3 on Opus 5.5 medium (headless launcher), per CLAUDE.md.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | base: 980 passed, 5 skipped (T-AUD-328 run, 2026-12-09) |
| step 2 | RAN | base: 249 passed |
| step 3 | RAN | base: 136 passed |
| step 4 | DEFERRED | the file does not exist on the base; asserts `<n> passed`, no failed |
| step 5 | SIMULATED | on the base the sed range prints 2 (lines `is_port = pressure < 1000.0` and `pressure_drop = (pressure < 280.0) …`); after R1 the gate holds none of the three literals, so 0 |

### Exclusivity ###
No other implementer runs.

### Progress hook ###
T-AUD-329: C5 fuel shortfall -> actual < 75 % of desired (new input); no fallback.

### Cold read ###
cold read 2026-12-09: skipped, plan-gated (Plan: NONE; no contradiction grep hit).

### Correction history ###
- correction 1 (2026-12-09, after the build): the soft hand-back (blocker JSON, class SCOPE) showed `apps/wired/tests/test_t_aud_4s_raw_obd_checked.py` pins `len(_OBD_RAW_RANGES) == 31`; the survey missed it (author miss). Added to Files to touch; Cowork applied 31 -> 32 inline (tier 1).
