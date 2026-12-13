# Progress Note — T-AUD-689 (OBDLab Gate Contract)

## First action & Baseline
- Branch: `agy/T-AUD-689` (expected per `T-AUD-689.go.txt` lane rule)
- BASE commit: `4bad18b7`
- `git status --porcelain` at initial precheck: clean (empty); at resume: Cowork's spec updates (`apps/wired/audit_tasks/T-AUD-689_obdlab_gate_contract_689(2).md`, `apps/wired/audit_tasks/authoring/T-AUD-689.author.md`) present and preserved.
- P0: `labs/obdlab/obdlab/core/analytics_preconditions.py:94`: `throttle = sanitized_pids.get("throttle_pos")`
- P1: `labs/obdlab/obdlab/core/analytics_preconditions.py:35`: `ECT_WARM_THRESHOLD = 70  # wiki: §9`
- P2: `labs/obdlab/obdlab/core/semantic_consistency_checker.py:21`: `_CUTOFF_ECT_COLD = 75         # wiki: §4.1 — thermal gate cutoff (°C)`
- P3: `labs/dtclab/dtclab/config/routing_tag_map.yaml:33-34,38-39`: `["^P013[0-9]$", "^P014[0-7]$"]` and `["^P015[0-9]$", "^P016[0-7]$"]`, tag `O2_HISTORY`
- Preconditions: all 8 named files present (`checked`).
- Validator confirmation: `labs/obdlab/obdlab/config/physical_sensor_bounds.json:58` validates `throttle_pos_pct`; `labs/obdlab/obdlab/schemas/payload.py:109` emits `throttle_pos_pct`.
- Wiki §9 confirmation: `labs/obdlab/wiki/OBDLab_KG_Wiki.md:394` stated `coolant_temp_c ≥ 70`.

### Baseline probes (Verification steps 1–3 on base)
- Step 1 (`F-C3-4.py`):
  ```
  F-C3-4: report probe FAILED (defect reproduces):
  throttle_pos_pct=100 -> gate=VALID emitted throttle_pos_pct=100.0
  throttle_pos=250 (no bounds row) -> gate=WOT_ACTIVE emitted throttle_pos_pct=0.0
  wideband lambda 1.2 at throttle_pos_pct=100 -> o2_failure_mode=WIDEBAND_OFFSET_CANDIDATE
  ```
- Step 2 (`F-C3-7.py`):
  ```
  F-C3-7: report probe FAILED (defect reproduces):
  ECT=69.9: gate=ENGINE_COLD engine_warmed=False bucket=COLD_OPEN_LOOP_INVALID total_trim=0.0 raw stft/ltft=12.0/10.0
  ECT=70.0: gate=VALID engine_warmed=False bucket=COLD_OPEN_LOOP_INVALID total_trim=0.0 raw stft/ltft=12.0/10.0
  ECT=72.0: gate=VALID engine_warmed=False bucket=COLD_OPEN_LOOP_INVALID total_trim=0.0 raw stft/ltft=12.0/10.0
  ECT=74.9: gate=VALID engine_warmed=False bucket=COLD_OPEN_LOOP_INVALID total_trim=0.0 raw stft/ltft=12.0/10.0
  ECT=75.0: gate=VALID engine_warmed=True bucket=STABILIZED_IDLE total_trim=22.0 raw stft/ltft=12.0/10.0
  ```
- Step 3 (`F-C3-18.py`):
  ```
  F-C3-18: report probe FAILED (defect reproduces):
  P0148: OBDLab gate=O2_FAULT_ACTIVE DTCLab tags=[]
  P0149: OBDLab gate=O2_FAULT_ACTIVE DTCLab tags=[]
  P0160: OBDLab gate=O2_FAULT_ACTIVE DTCLab tags=['O2_HISTORY']
  P0161: OBDLab gate=O2_FAULT_ACTIVE DTCLab tags=['O2_HISTORY']
  P0162: OBDLab gate=VALID DTCLab tags=['O2_HISTORY']
  P0167: OBDLab gate=VALID DTCLab tags=['O2_HISTORY']
  OBDLab set size=32
  ```
- Baseline suites (Steps 4–5): `labs/obdlab`: `568 passed in 1.45s`; `labs/dtclab`: `594 passed in 3.97s`.

## Readiness challenge
- (a) Starting state matches task: PASS (`4bad18b7`, P0/P1/P2/P3 confirmed, all 8 preconditions exist, baseline suites 568/594 pass).
- (b) Test fails for intended reason: PASS (probes F-C3-4, F-C3-7, F-C3-18 and all 5 NEW tests in `test_t_aud_689_gate_contract.py` fail on base for their finding reasons).
- (c) Independently derived decisive expected value compared with test: PASS (`throttle_pos_pct` = 95/100 -> `WOT_ACTIVE` and wideband `NO_FAULT`; `ECT_WARM_THRESHOLD` = 75 so ECT 70.0–74.9 -> `ENGINE_COLD`; `O2_FAULT_DTCS` = P0130–P0147 ∪ P0150–P0167, 36 codes, so P0148/P0149 -> `VALID` and P0162–P0167 -> `O2_FAULT_ACTIVE`).
- (d) No contradiction or missing decision prevents implementation: PASS (Cowork confirmed the prior `SCOPE` finding and added `test_analytics_preconditions.py`, `test_o2_normalizer.py`, and `logset.json` to `### Files to touch ###`; `T-AUD-689.blocker.json` removed on resume).
- (e) Teach-back: Update OBDLab's trim-analytics gate and wideband-offset check to read `throttle_pos_pct`, align `ECT_WARM_THRESHOLD` (and wiki §9) to `75`, and align `O2_FAULT_DTCS` to DTCLab's 36-code `O2_HISTORY` set; verify via probes F-C3-4/7/18, a new unit test file, and full `obdlab` + `dtclab` pytest suites.
- Assumptions worked past: In `labs/obdlab/tests/unit/test_analytics_preconditions.py`, also updated `_healthy_pids` (`"throttle_pos"` -> `"throttle_pos_pct"`), `test_gate6_not_wot_pass`, and `test_gate6_throttle_missing_pass` (`del pids["throttle_pos_pct"]`) alongside lines 60, 197, 204, 276, 292 so the Gate 6 helper and tests remain consistent on `throttle_pos_pct`; kept `assert "P0161" in O2_FAULT_DTCS` in `test_o2_fault_dtcs_bounds` while adding `assert "P0167" in O2_FAULT_DTCS` and updating count to `36` per R4.

## Red Gate (NEW tests on base before code edits)
Command: `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=C:\4DApp\.agy\T-AUD-689\labs\obdlab C:\4DApp\.venv\Scripts\python.exe -m pytest -p no:cacheprovider --tb=short tests/unit/test_t_aud_689_gate_contract.py` (from `labs/obdlab`): `5 failed in 0.32s`:
- `test_r1_wot_uses_throttle_pos_pct` (`test_t_aud_689_gate_contract.py:52`): `AssertionError: assert <TrimAnalyticsGate.VALID: 'VALID'> == <TrimAnalyticsGate.WOT_ACTIVE: 'WOT_ACTIVE'>`
- `test_r1_wideband_offset_uses_throttle_pos_pct` (`test_t_aud_689_gate_contract.py:75`): `AssertionError: assert <O2FailureMode.WIDEBAND_OFFSET_CANDIDATE: 'WIDEBAND_OFFSET_CANDIDATE'> == <O2FailureMode.NO_FAULT: 'NO_FAULT'>`
- `test_r2_ect_below_75_not_valid` (`test_t_aud_689_gate_contract.py:92`): `AssertionError: assert 70 == 75`
- `test_r3_p0148_p0149_not_o2_fault_active` (`test_t_aud_689_gate_contract.py:105`): `AssertionError: assert 'P0148' not in frozenset({...})`
- `test_r3_p0162_p0167_are_o2_fault_active` (`test_t_aud_689_gate_contract.py:114`): `AssertionError: assert 32 == 36`

## VERIFICATION GATE
- Verdict: **CLEAN**
- Static checks on touched `.py` files:
  - `C:\4DApp\.venv\Scripts\python.exe -m py_compile` (5 `.py` files): exit `0`
  - `py -m ruff check` (5 `.py` files): `All checks passed!` (exit `0`)
  - `py -m ruff check --select S` (`analytics_preconditions.py`, `o2_normalizer.py`): `All checks passed!` (exit `0`)
  - `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` (`analytics_preconditions.py`, `o2_normalizer.py`, `test_t_aud_689_gate_contract.py`): `0 errors, 0 warnings, 0 informations` (exit `0`)
- Verification steps (with `PYTHONPATH=C:\4DApp\.agy\T-AUD-689\labs\obdlab`, without `-I`, `-X utf8` per `T-AUD-689.go.txt`):
  - Step 1 (`F-C3-4.py`): `F-C3-4: report probe PASSED (defect not reproduced)`
  - Step 2 (`F-C3-7.py`): `F-C3-7: report probe PASSED (defect not reproduced)`
  - Step 3 (`F-C3-18.py`): `F-C3-18: report probe PASSED (defect not reproduced)`
  - Step 4 (`labs/obdlab` pytest): `573 passed in 1.34s` (568 base + 5 NEW tests, 0 failed, 0 errors)
  - Step 5 (`labs/dtclab` pytest): `594 passed in 3.62s` (0 failed, 0 errors)
  - Step 6 (`git diff HEAD --stat` & `git status --porcelain`): only authorised `### Files to touch ###` paths plus Cowork's pre-existing task-spec edits (`T-AUD-689_obdlab_gate_contract_689(2).md`, `authoring/T-AUD-689.author.md`).

## CODE REVIEW
- 1. **Scope (PASS):** Every edited line traces directly to R1–R4 and `### Files to touch ###`. Out-of-scope files (DTCLab routing map, probes, claim registers, F-C3-15, F-C3-3) untouched.
- 2. **Contracts (PASS):** `throttle_pos_pct` matches `physical_sensor_bounds.json:58` and `payload.py:109`; `O2_FAULT_DTCS` matches DTCLab `routing_tag_map.yaml` `O2_HISTORY` (36 codes: P0130–P0147, P0150–P0167).
- 3. **Provenance (PASS):** `ECT_WARM_THRESHOLD = 75  # wiki: OBDLab_KG_Wiki.md §4.1`, `OBDLab_KG_Wiki.md:394` updated with `(aligned to §4.1, T-AUD-689)`, and `O2_FAULT_DTCS` carries `# SAE J2012 O2 sensor codes; same set as DTCLab routing_tag_map O2_HISTORY (T-AUD-689)`.
- 4. **Boundaries (PASS):** Zero cross-lab imports; `O2_FAULT_DTCS` is copied locally in `obdlab` with no import from `dtclab`.
- 5. **Tests (PASS):** All 5 NEW tests failed on base for the finding's reason and pass after; 3 existing pinning test/fixture files updated in place preserving all other assertions; no network calls.
- 6. **Structural craft (PASS):** Minimal, readable diffs; `ruff` and `pyright` clean with 0 warnings/errors.

## Time
| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| precheck | 2026-12-13T21:26:15Z | 2026-12-13T21:28:33Z | 2.3 | ABSENT |
| implement | 2026-12-13T21:50:39Z | 2026-12-13T21:52:02Z | 1.4 | ABSENT |
