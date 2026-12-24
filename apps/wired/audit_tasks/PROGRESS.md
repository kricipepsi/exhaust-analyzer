# audit — Progress Ledger (app-scoped fix rows from `audit/FIX_PLAN.md`)

**Tasks dir:** `apps/wired/audit_tasks/` · **Mode:** STRICT · **ID prefix:** `T-AUD-` (ceiling 99)
**Scope:** the app-scoped rows of the 2026-10-17 audit (T-AUD-1a, T-AUD-1b, later T-AUD-10). Lab-scoped rows
(T-AUD-2, 3, 5, 8, 9) get packs in their lab's own `tasks/`. Source of every row: `audit/FIX_PLAN.md`.
**Branch rule:** one `fix/<ID>` branch per row, cut from `audit-r2`; never `main` (`main` redeploys Render).
**Last updated:** 2026-11-02 (Windows Cowork: rewritten to the loop column contract; T-AUD-1a re-authored).

Gate blocks go in `progress_notes/<ID>.md`. Cells stay under 120 characters and never contain `|`.

**Era 1 (closed 2026-12-06, T-LOOP-35):** done, superseded and deleted rows up to T-AUD-115 moved verbatim to `PROGRESS_ERA1.md`. Open rows stay here.

**Era 2 (closed 2026-12-08, Windows Cowork overnight):** 165 done, superseded and deleted rows up to T-AUD-248 moved verbatim to `PROGRESS_ERA2.md` (PROGRESS.md crossed the 90000 B era threshold; `gen_dispatch --check` failed). Open rows stay here.

**Era 3 (closed 2026-12-10, Windows Cowork):** 176 done, superseded and done-superseded rows moved verbatim to `PROGRESS_ERA3.md`. Open rows stay here.

**Era 5 (closed 2026-12-12, Windows Cowork overnight):** 102 closed rows moved verbatim to `PROGRESS_ERA5.md` (PROGRESS.md crossed the 90000 B era threshold; `gen_dispatch.py --check` failed). Open rows stay here.

**Era 6 (closed 2026-12-13, Windows Cowork overnight):** 84 closed rows moved verbatim to `PROGRESS_ERA6.md` (PROGRESS.md crossed the 90000 B era threshold; `gen_dispatch.py --check` failed). Open rows stay here.

**Era 7 (closed 2026-12-14, Windows Cowork):** 70 closed rows moved verbatim to `PROGRESS_ERA7.md` (PROGRESS.md crossed the 90000 B era threshold after the 130 logic fix rows T-AUD-788..917; `gen_dispatch.py --check` failed). Open rows stay here.

**Era 8 (closed 2026-12-15, Windows Cowork):** 95 closed rows moved verbatim to `PROGRESS_ERA8.md` (PROGRESS.md crossed the 90000 B era threshold and the 100000 B cap; loop regression test_loop_31i failed). Open rows stay here.

**Era 9 (closed 2026-12-15, Windows Cowork):** 41 closed rows moved verbatim to `PROGRESS_ERA9.md` (PROGRESS.md crossed the 90000 B era threshold; loop regression test_loop_31i failed). Open rows stay here.

**Era 11 (closed 2026-12-24, Windows Cowork):** 79 closed rows moved verbatim to `PROGRESS_ERA11.md` (PROGRESS.md crossed the 90000 B era threshold; loop regression test_loop_31i failed). Open rows stay here.

## Task log

| ID | Task file | Status | Blocked by | Date | Score | Note |
|---|---|---|---|---|---|---|

**Status values:** `pending` · `in_progress` · `done` · `blocked` · `deferred` · `superseded`
**Score** (column 6, checked by `ops/gen_dispatch.py`): the routing score `N/5`, the same `N` as the file name's `(N)`.
**Runnability:** `pending` = runnable now (the spec exists and every Blocked-by is `done`); otherwise `deferred`.
| T-AUD-1086 | (not authored) | deferred | T-AUD-1071 | 2026-12-24 | 3/5 | No-catalyst healthy idle for open-loop EFI and carburettor cars. Answer 63 gives ranges without quotes (open-loop EFI: CO 0.5-2.0, HC 50-300, CO2 13.0-14.6, O2 0.2-1.5, lambda 0.94-1.02; carburettor: CO 0.8-3.0, HC 100-350, CO2 12.0-14.2, O2 0.1-1.0, lambda 0.90-1.00). Waits on verbatim quotes from its named sources (ZAWM Abgasdiagnose PDF, Porsche 944 manual, VW Weber 32 TLA). |
| T-AUD-1088 | (not authored) | deferred | T-AUD-1082 | 2026-12-24 | 3/5 | DEFERRED to the ECO app scope (operator 2026-12-24: 'just basic wideband functionality for now, more in detail in eco app scope'). Exhaust leak between a true wideband and the tailpipe is missed. Real car, leak confirmed by hand 2026-08-25 (`C:/ECO/ECO_NEW/EXHAUST_LEAK_ASSESSMENT_2026-08-25.md`; readings `data/ECOdocs/live_session_1/stage_readings.md`, `live_session_3/ve/post_burn_readings.md`, read-only). Measured (`C:/4DApp/recheck/scratch/wbvems/real.py`, empty VIN, symptom poor MPG): idle CO 1.0 CO2 13.0 O2 1.5 HC 199, wideband 0.9995 -> CF-001 0.90 abstained; loaded idle -> MF-001 0.95; warm idle CO 0.97 CO2 13.3 O2 1.24 HC 181, wideband 1.00 -> CF-001 0.90; bias O2_SENSOR_BIASED_HIGH each time; no EL rule in any sibling list. Expected: gas leaner than the wideband plus excess O2 plus low CO+CO2 gives an EL candidate ahead of a sensor-bias verdict; a truly offset wideband on undiluted gas must still be found. CF-001 may be partly right (catalyst never proven). Survey first: repeat with the 1997 horizon and other symptoms. |
| T-AUD-1089 | (not authored) | deferred | T-AUD-1087 | 2026-12-24 | 2/5 | DEFERRED to the ECO app scope (operator 2026-12-24: 'just basic wideband functionality for now, more in detail in eco app scope'). Standalone-ECU entry: the VEMS EGO correction (Gego, 100 % = neutral) becomes STFT = Gego - 100 (93.6 -> -6.4); LTFT 0 because VEMS reports none. Check the sign in `C:/ECO/ECO_NEW` before authoring. |
| T-AUD-1090 | (not authored) | deferred | T-AUD-1084 | 2026-12-24 | 2/5 | DEFERRED to the ECO app scope (operator 2026-12-24: 'just basic wideband functionality for now, more in detail in eco app scope'). Rest of T-AUD-1084: accept wideband lambda above 1.3 (overrun, very lean) at input, up to the SAE J1979 PID range 0 to < 2 (answer 31:79), and keep the diagnostic clamp separate and visible. Limits: `o2_normalizer.py` _LAMBDA_MAX, `composition.py` _OBD_WIDEBAND_LAMBDA_MAX, `ui_payload.py` UPSTREAM_O2_WIDEBAND_*. |
| T-AUD-1093 | (not authored) | pending | T-AUD-1091 | 2026-12-24 | 2/5 | A car with has_catalyst=False still gets catalyst rules. Measured 2026-12-24 (`C:/4DApp/recheck/scratch/sim1091/var.py`): de-cat, NOx 300 -> CF-001 0.951; NOx 250 on clean gas -> CF-001 0.901. The shim never reads has_catalyst (`request.has_catalyst` reaches the router only). Ruling: no CF-* rule may win or appear as a sibling when has_catalyst is False. |
| T-AUD-1095 | (not authored) | pending | T-AUD-1091 | 2026-12-24 | 3/5 | MF-001 (ignition misfire) fires at 0.901 on HC >= 200 ppm alone, the pattern of T-AUD-1091. Measured (`C:/4DApp/recheck/scratch/sim1091/mf001.py`): rich gas (CO 4.0, lambda 0.88) gives RM-002 at HC 199 and MF-001 at HC 210; a de-cat car at HC 210 gives MF-001. The rule describes high HC AND high O2 with a P0300 code. Survey first: count the v7 misfire cases that rest on HC alone before any guard. |
