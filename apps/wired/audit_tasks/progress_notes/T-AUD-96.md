# T-AUD-96 — G15 ruling + fix (Windows Cowork inline, 2026-12-06; OBDLab VE sensor skew, P107, design value)

- Ruling: FAULT_VE_SENSOR_SKEW at VE > 85 % (NA engine, STABILIZED_IDLE): wiki OBDLab §6.4 OW0071
  (`labs/obdlab/wiki/OBDLab_KG_Wiki.md:244`) and `labs/comlab/comlab/schemas/vocabulary.py:351` say > 85; the code
  cited §6.4 but used 90. Expected idle VE 0.65-0.70. Lost: keep 90 (no source; the cited section says 85).
- Code: `labs/obdlab/obdlab/core/ve_engine.py:50` `_CUTOFF_VE_SKEW` 90.0 -> 85.0 (+ docstring); OBDLab vocabulary
  comment; `docs/ADR_OBDLab.md:162`, `docs/BDD_OBDLab.md:153`, `docs/LLD_OBDLab.md:179`. The wiki `Physics_Gate_3`
  row (`OBDLab_KG_Wiki.md:140`, > 90) is the removed gate (PRD: superseded) and stays as a record.
- Pin: `labs/obdlab/tests/test_t_aud_96_ve_skew.py`. Suites: obdlab 557/2, comlab 639, registry 559/5, wired 193.
  Corpus changed 0 of 314, accuracy 223.
- Second review: DeepSeek APPROVE (`recheck/codex/T-AUD-96_review.md`). Branch `fix/T-AUD-96`.
