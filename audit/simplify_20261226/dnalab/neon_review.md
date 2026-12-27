# Second-Model Review — DNALab Root-Cause Simplification (T-AUD-1295)

Reviewed `C:/4DApp/recheck/scratch/simp_dnalab_20261226/REPORT.md` against clone `C:/4DApp/repo` at `8f9e66cfe1e6286e5be983554b961acf05d9e640` (branch `audit-T-AUD-fixes-20261211`). All probes and v7 corpus runs (293 viable petrol cases × `BASIC` + `FULL_CITROEN10` = 586 diagnoses) were executed read-only in memory via `C:/4DApp/.venv/Scripts/python.exe -B -` with `PYTHONDONTWRITEBYTECODE=1`.

---

## G1: CONFIRM

### Verification summary
1. **Cause (`gaslab/rule_engine.py:182-194`):** Verified by single-branch ablation (`DROP_LAM_ONLY`, `DROP_CO_ONLY`, `G1_BOTH`). `_coc_adjust_normal_bounds` is the only consumer of `target_lambda_v112` and `co_low_idle` in `labs/gaslab/gaslab/*.py`.
   - Dropping only `target_lambda_v112 ± 0.005` fixes `CIT`, `SU`, `BMW` (`TIMING_RETARDED -> NORMAL_OPERATION`), while `OP` (`co_low_idle=0.008`), `Z` (`0.01`), `K` (`0.008`), `LO` (`0.02`) remain `TIMING_RETARDED` and P0011 remains `CT-007`.
   - Dropping only `co_low_idle` leaves all 7 failing VINs as `TIMING_RETARDED` because base `lambda_chem = 1.0073` exceeds `1.000 ± 0.005` and `1.002 ± 0.005`.
   - Dropping both dissolves T-AUD-1167 and T-AUD-1219 together.
2. **Removal:** All 9 tested VIN configurations return `NORMAL_OPERATION` (`NF-001 0.93`) on base PART/FULL samples, and P0011 on all 6 previously-failing HIGH VINs matches the no-VIN control (`OPTIMAL_HEALTH`, abstained, `NOT_ASSESSED`). Neither member is papered over.
3. **Safety (v7 corpus, 586 diagnoses):**
   - `BASIC`: 0 moved, 0 NEW FALSE-HEALTHY, right family `238 -> 238`, 0 exceptions.
   - `FULL_CITROEN10`: 2 moved (`CSV-068`, `YAML-CSV68`, both `exp=no_fault`, `VL-002 0.75 abst=True WARNING_DEGRADED_PERFORMANCE -> OPTIMAL_HEALTH 0.0 abst=True NOT_ASSESSED`), 0 NEW FALSE-HEALTHY, right family `235 -> 237`, 0 exceptions.
   - All 6 non-verdict changes independently reproduced and explained: `PDF-HI-005` and `PDF-HI-010` (`exp=no_fault`, healthy gas `lambda_chem=1.0104/1.0087`, 0 DTCs) move `TIMING_RETARDED -> NORMAL_OPERATION` and severity `NOT_ASSESSED -> OPTIMAL_HEALTH`; 4 `ecu_fault` cases (`era3_020`, `CSV-072`, `YAML-CSV72` at `lambda=1.0059`, `case_027` at `1.0183`) shift gas from false `TIMING_RETARDED` to `NORMAL_OPERATION`, keeping `EF-004` (`1.00 -> 0.95`).
4. **Domain:** G1 introduces no new numbers. Retained ontology `NORMAL_OPERATION` lambda `[0.97, 1.03]` and `_euro_thresholds` idle CO ceilings (`0.5%` Euro 1–2, `0.3%` Euro 3–5) trace to DVSA S009 (`S009.md:232-233, 437`; noting `0.97–1.03` is legally the fast-idle window and Euro 3→`0.3%` approximates the 1/9/02 cut-off, both already used in basic mode). The deleted CoC `±0.005` / `co_low_idle` diagnostic bounds have no primary diagnostic source (`NEEDS SOURCE`), and `co_low_idle = 0.008%` is below workshop analyser tolerance (OIML R 99).
5. **Simpler:** Keeping the 5-line `_coc_adjust_normal_bounds` wrapper (net −30 lines) is minimal and avoids breaking direct unit-test imports (`labs/gaslab/tests/test_t_aud_673_d17.py`, `labs/gaslab/tests/unit/test_rule_engine.py`).

### Probe & measured output
In-memory monkeypatch of `gaslab.rule_engine._coc_adjust_normal_bounds` with ablation variants + full v7 corpus (YAML cache verified byte-identical against uncached on 20 cases):
```text
DNA decodes:
  CIT: lam=1.0   co_lo=0.5   | SU: lam=1.0   co_lo=0.3   | H/R18A2: lam=1.006 co_lo=0.2
  OP : lam=1.0   co_lo=0.008 | Z : lam=1.002 co_lo=0.01  | K/K20A2: lam=1.002 co_lo=0.008
  LO : lam=1.0   co_lo=0.02  | BMW: lam=1.002 co_lo=0.065

BASE          : N:NORM CIT:TIMI SU:TIMI OP:TIMI Z:TIMI K:TIMI LO:TIMI H:NORM BMW:TIMI | P0011: N:OPT CIT:CT-007 OP:CT-007 K:CT-007 H:OPT
DROP_LAM_ONLY : N:NORM CIT:NORM SU:NORM OP:TIMI Z:TIMI K:TIMI LO:TIMI H:NORM BMW:NORM | P0011: N:OPT CIT:OPT    OP:CT-007 K:CT-007 H:OPT
DROP_CO_ONLY  : N:NORM CIT:TIMI SU:TIMI OP:TIMI Z:TIMI K:TIMI LO:TIMI H:NORM BMW:TIMI | P0011: N:OPT CIT:CT-007 OP:CT-007 K:CT-007 H:OPT
G1_BOTH       : N:NORM CIT:NORM SU:NORM OP:NORM Z:NORM K:NORM LO:NORM H:NORM BMW:NORM | P0011: N:OPT CIT:OPT    OP:OPT    K:OPT    H:OPT

v7 G1:
  BASIC: moved=0 NEW_FH=0 right=238->238 EXC=0
  FULL_CITROEN10: moved=2 ({'no_fault': 2}) NEW_FH=0 right=235->237 EXC=0
    MOVED CSV-068, YAML-CSV68: VL-002(0.75,abst=True,WARNING) -> OPTIMAL_HEALTH(0.0,abst=True,NOT_ASSESSED) [exp=no_fault]
    OTHER PDF-HI-005, PDF-HI-010: sev NOT_ASSESSED -> OPTIMAL_HEALTH [exp=no_fault]
    OTHER era3_020, CSV-072, YAML-CSV72, case_027: EF-004 conf 1.0 -> 0.95 [exp=ecu_fault]
```

---

## G2: NARROW delete the live Stage D call in `fault_atlas_router.py:426-462` (−37 lines) instead of only blanking return fields in `power_loss_analytics.py` while still running `estimate_kinetic_loss(cylinder_count or 4) -> _map_severity`

### Verification summary
1. **Cause:** Confirmed that `composition.py:588` (`cylinder_count=int(vin_dna.get("cylinder_count") or 4)`), `power_loss_analytics.py:228-252`, and `fault_atlas_router.py:426-462` emit the fabricated `kinetic_power_loss_pct` (T-AUD-1221) and `catalyst_efficiency_index_pct` (T-AUD-1220).
2. **Removal & papering-over defect:** G2's proposed diff (`power_loss_analytics.py`, −13 lines) does pass all 9 member probes (`kpl=None, chi=None`) and all 586 v7 diagnoses (0 moved, 0 new FH), **but its rationale ("Preserve the existing severity calculation internally") is wrong on the live pipeline and papers over T-AUD-1221 for direct callers:**
   - Across all non-test `.py` files in `labs/comlab` and `apps/`, `FaultAtlasRouter.route()` (`labs/comlab/comlab/core/fault_atlas_router.py:433`) is the **only** caller of `PowerLossAnalytics.compute()`.
   - Lines `454-460` of `fault_atlas_router.py` **never read `stage_d.severity_level`** (severity comes from `integration_shim.py`, per comment T-AUD-824 C2); they only copy `kinetic_power_loss_pct` and `catalyst_efficiency_index_pct` over `integration_shim.py:2038-2040`, which **already initializes both to `None`**.
   - Thus G2's diff leaves `FaultAtlasRouter.route()` executing `estimate_kinetic_loss(..., cylinder_count=4)` and `_map_severity()` on every diagnosis purely to overwrite `(None, None)` with `(None, None)`.
   - Meanwhile, any direct caller of `PowerLossAnalytics.compute()` still gets a `severity_level` fabricated from the assumed 4-cylinder default while `kinetic_power_loss_pct` is `None` (`cyl=4 -> CRITICAL_IMMEDIATE_STOP` vs `cyl=6 -> WARNING_DEGRADED_PERFORMANCE` on the rich member gas).
3. **Safety (v7 corpus, 586 diagnoses):** Both G2's diff and the cleaner narrowing (`fault_atlas_router.py:426-462` deleted) produce 0 moved, 0 NEW FALSE-HEALTHY, 0 severity/confidence diffs, and 0 non-`None` percentages across all 586 diagnoses.
4. **Domain:** Confirmed `DISPUTE` and `NEEDS SOURCE`: tailpipe five-gas readings without an upstream reference cannot establish conversion efficiency, and the `PowerLossAnalytics` engine-out constants (`0.65`, `0.15`, `250 ppm`, `0.70/0.30`) and kinetic-loss scaling factors (`4.5`, `1.2`, `6.0`, `0.8`, `4.0/cyl`) have no primary source.
5. **Simpler / recommended narrowing:** Delete the 37-line Stage D call block at `labs/comlab/comlab/core/fault_atlas_router.py:426-462` (−37 lines vs G2's −13 lines) so the live route stops running dead analytics altogether (if `PowerLossAnalytics.compute()` itself is kept for compatibility, also remove the `estimate_kinetic_loss` / `_map_severity` dependency or mark `severity_level="NOT_ASSESSED"` rather than hiding the percentage while still computing severity from `cylinder_count or 4`). Note also that removing `fault_atlas_router.py:426-462` leaves `composition.py:253-257` (`downstream_o2_present` on `OrchestratorInboundRequest`) with zero live diagnostic consumers in COMLab.

### Probe & measured output
```text
G2 proposed diff (member probes, all 9):
  H_base, H_co15, H_P0420, N_b1s2_blk, N_b1s2_65, N_rich, GOLF_rich, H_rich, J_rich:
    BASE: kpl in {0.3, 0.9, 24.0, 16.0}, chi in {74.9, 28.2, 0.0, None}
    G2  : all 9 -> kpl=None, chi=None; code/conf/sev unchanged

Direct PowerLossAnalytics().compute() under G2 proposed diff (rich gas HC=250, CO=4.0, CO2=12.6, O2=0.3):
  cyl=4: kpl=None chi=None sev=CRITICAL_IMMEDIATE_STOP
  cyl=6: kpl=None chi=None sev=WARNING_DEGRADED_PERFORMANCE

v7 G2 proposed diff:
  BASIC: moved=0 NEW_FH=0 right=238->238 | FULL_CITROEN10: moved=0 NEW_FH=0 right=235->235 | non-None kpl/chi=0

v7 G2-alt (delete fault_atlas_router.py:426-462, -37 lines):
  verdict/conf/abst/sev diffs=0 across 586 diagnoses, non-None kpl/chi=0, NEW_FH=0
```

---

## G3: NARROW close the `ui_payload.py:1071` VIN-leak gap (direct callers with `dna_module=False` or rejected HIGH still forward the VIN), record echo-audit VIN replacement, and trim redundant `app.py:362,383,808` checks

### Verification summary
1. **Cause (`app.py:343-409`, `ui_payload.py:1071`):** Confirmed. Unticking "Use this decoded DNA" sets `use_decoded_dna=False` and `vin_confidence="NONE"` in `app.py`, while `ui_payload.py:1071` unconditionally forwards `widgets["vin"]` to `composition.diagnose()`, which re-decodes it as HIGH.
2. **Removal (verified via real Streamlit `AppTest.from_string`, which the worker did not run):**
   - Inside the Streamlit form (`app.py`), G3's diff **works end-to-end**: on `CIT` (`VF7SA5FR8AW511081`) with "Use this decoded DNA" unchecked and `6700 rpm`, `AppTest` hides Hardware Overrides, renders basic PID $13 + O2 selectbox, sends `raw_payload["vin"] = "UNKNOWNVIN0000000"`, and returns `NF-001` (`vin_confidence="NONE"`) instead of crashing with `PIDValidationError`; PARTIAL `J` (`1C3ANE9L34X009518`) preserves `raw_payload["vin"] = "1C3ANE9L34X009518"` (`vin_confidence="PARTIAL"`).
   - **Narrowing gaps found:**
     1. **`ui_payload.py:1071` is untouched despite being named as Cause:** Direct callers of `ui_payload.build_diagnose_payload(widgets)` with `vin=CIT, use_decoded_dna=False, vin_confidence="NONE"` — and even with `dna_module=False` — still emit `raw_inputs["vin"] = "VF7SA5FR8AW511081"`. At minimum `ui_payload.py:1071` must gate `vin` on `widgets.get("dna_module")` (and an explicit rejection flag or actual decoded confidence in `widgets` if `build_diagnose_payload` is to enforce T-AUD-1204 independently of `app.py`).
     2. **Echo-audit side effect not disclosed in `REPORT.md`:** Setting `vin_input = ""` in `app.py:345` causes `user_input_echo_audit` ("Show what I typed") to display `vin: UNKNOWNVIN0000000` instead of the typed VIN (acceptable if intentional, but should be explicit).
     3. **Remaining redundant checks in `app.py`:** G3 simplified line 409 (`if vin_confidence == "HIGH":`), but `app.py:362` (`if not (dna_module and use_decoded_dna and dna):`), `app.py:383` (`if dna_module and use_decoded_dna and dna:`), and `app.py:808` (`use_decoded_dna if dna_module else False`) remain redundant because `use_decoded_dna` can only become `True` at line 344.
3. **Safety:** v7 bypasses `apps/ui` (`0/0` moved, `0/0` new FH); safety rests on the `AppTest` verification above and existing `apps/ui/tests/test_t_aud_4o_partial_decode_basic_mode.py` (which relies on PARTIAL VINs staying intact in basic mode).
4. **Domain:** No domain numbers introduced or depended on.
5. **Simpler:** `app.py` diff is −1 line; trimming lines `362/383/808` simplifies further without behavior change, and gating `ui_payload.py:1071` on `dna_module` closes the direct-caller leak in 1 line.

### Probe & measured output
```text
Streamlit AppTest.from_string (exact G3 diff on apps/ui/app.py, real form submit):
  BASE    CIT unchecked 6700rpm: raw_vin='VF7SA5FR8AW511081', code=None, errors=['Diagnostic calculation failed: engine_rpm 6700 exceeds DNA rated_rpm 6000 * 1.05 = 6300.0']
  PATCHED CIT unchecked 6700rpm: raw_vin='UNKNOWNVIN0000000', code='NF-001', vconf='NONE', errors=[]
  PATCHED J   partial   800rpm : raw_vin='1C3ANE9L34X009518', code='NF-001', vconf='PARTIAL', errors=[]

Direct ui_payload.build_diagnose_payload(widgets) (unpatched by G3):
  CIT_off         (dna_mod=True,  use_dna=False, conf=NONE) -> raw['vin']='VF7SA5FR8AW511081'
  CIT_dna_mod_off (dna_mod=False, use_dna=False, conf=NONE) -> raw['vin']='VF7SA5FR8AW511081'

u.input_echo_rows(diagnose(raw).user_input_echo_audit) with vin="":
  ('Vehicle and symptom', [('vin', 'UNKNOWNVIN0000000'), ...])
```

---

## G4: CONFIRM (rejection confirmed)

Independently verified deleting `registry/integration_shim.py:1454-1455` on the v7 corpus:
```text
G4-del BASIC         : moved=12 NEW_FH=3 ['EXT-230|BASIC', 'YAML-CSV25|BASIC', 'YAML-TC46|BASIC']
G4-del FULL_CITROEN10: moved=12 NEW_FH=0 []
```
The worker's rejection of G4 is sound.

---

## Other

- **Duplicate-session check (`2026-12-26 13:36–13:55`):** Audited all three files in `C:/4DApp/recheck/scratch/simp_dnalab_20261226/` (`prompt.md`, `REPORT.md`, `REPORT.md.log`). **No mixed-session output found.** `REPORT.md.log` contains exactly one Codex run (`OpenAI Codex v0.179.0`, `session id: 01a2b25c-af63-7b93-949e-ebf641769d0a`, started `2026-12-26T12:39:13Z` / 13:39:13 CET, 1 `user` prompt, 46 `exec` turns, `123,749` tokens used). The two `SIMPLIFY: DONE` markers (lines 7447 and 8431) are byte-for-byte identical 982-line copies of `REPORT.md` printed before and after `tokens used`.
- **Combined safety (`G1 + G2` in memory; `G3` UI-only):** Independently reproduced `BASIC` 0 moved (`238 -> 238`), `FULL_CITROEN10` 2 moved (`235 -> 237`, both `no_fault`), **0 NEW FALSE-HEALTHY**, 0 exceptions.
- **Minor report inaccuracies noted:**
  1. `REPORT.md` G1 table lists `BMW` (`VBANE535Z5A123456`) as `— / —`; it actually decodes `target_lambda_v112=1.002`, `co_low_idle=0.065` (so it failed `1.002 ± 0.005` against `1.0073`, not missing fields).
  2. `REPORT.md` G3 rejected the `ui_payload.py` attempt using two PARTIAL controls whose differences are weak evidence: `1C3ANE9L34X009518` (`16.0% -> 24.0%`, a percentage G2 deletes) and `WVWZZZ3BZYP123456` (`SF-001 .95 -> green abstention`, which is open era-boundary defect `T-AUD-1174`, `HORIZON_LEGACY` 2000 vs `HORIZON_ADAPTIVE` 2001). Preserving PARTIAL VINs in basic mode is nevertheless justified by `cylinder_count_decoded` / `engine_displacement_liters` and `test_t_aud_4o_partial_decode_basic_mode.py`.
- **Clone hygiene:** `C:/4DApp/repo` untouched (`8f9e66cfe1e6286e5be983554b961acf05d9e640`, clean working tree); no files written outside `neon_review.md`.

VERDICT: APPROVE-WITH-NARROWING
