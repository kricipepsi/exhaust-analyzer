# T-AUD-577 — authoring sidecar (Windows Cowork, 2026-12-12)

Input: the T-AUD-577 ledger survey (Cowork inline) and the measured patch `C:/4DApp/recheck/T-AUD-577/variant.patch`.
Tier 3 (guard logic): Opus 5.5 medium headless; Plan NONE (one small guard, measured); Codex reviews the result.

### Verified context ###
1. At BASE f45ea616: P0 at integration_shim.py:270 (`_Observation`), P1 at :628 (`_build_observation`), P2 at the end
   of `_has_own_strong_evidence` (:968). `_has_own_strong_evidence` is called twice: the C3 guard (T-AUD-583) and the
   C6 guard (T-AUD-568). DTCLab emits `pending_dtcs` (`labs/dtclab/dtclab/core/data_fusion_sanitizer.py`, `$07`);
   `comlab/schemas/ingestion.py` carries the field. MF-001's only DTC row is any_match P0300-P0312, SUGGESTIVE.
2. Probe (`C:/4DApp/recheck/T-AUD-577/probe.py`) at BASE and with the patch: the P3 values. With the patch,
   `_build_observation` on `{"dtc_lab_output": {"confirmed_dtcs": [], "pending_dtcs": ["P0300"]}}` gives `dtcs []`,
   `pending_dtcs ['P0300']`; at BASE the attribute is absent.
3. Survey: no v7 row has a pending code (`dtc_pending_json` empty on all 314). The wider variant (pending joins
   `obs.dtcs`) changed 0 of 314. The patch run `20261212_140740` vs `20261212_122914`: `compared 314`, no line.
4. With the patch, `check_code_claims --group comlab` gives `CLAIMS FAIL 55` from moved lines; R4 repairs them.

### Rulings and the tradeoff that lost ###
- Pending codes count only in `_has_own_strong_evidence`. Lost: (a) pending codes join `obs.dtcs` (DTCLab weights them
  below confirmed codes; a pending code would then lift every DTC-row score and satisfy GATING rows); (b) a C6-only
  flag argument (two call sites, one rule; a pending misfire code is the same own evidence under C3).
- Proof by unit tests: the corpus cannot measure the fix (P4).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | patch applied: `1084 passed, 5 skipped` (the R2 tests are new) |
| step 2 | SIMULATED | patch applied: `212 passed` |
| step 3 | SIMULATED | patch run: counts block printed |
| step 4 | SIMULATED | patch run vs `20261212_122914`: `compared 314` only |
| step 5 | DEFERRED | four `CLAIMS OK` after R4 |
| step 6 | DEFERRED | `OK facts` after R4 |
| step 7 | DEFERRED | nothing for this row's files |

### Exclusivity ###
Edits `integration_shim.py`, the comlab-code register and the facts files. Not parallel with another shim row or a
FACTS.csv row (T-AUD-566 builds facts, T-AUD-575): Cowork runs T-AUD-566 slices that edit only RULINGS.csv inputs and
builds no facts while this row runs.

### Progress hook ###
T-AUD-577: pending DTC counts as own evidence in the C3/C6 guard only; unit-test proof, corpus 0 changes expected.

### Cold read ###
skipped, plan-gated: no trigger fired at first dispatch.

### Correction history ###
(none)
