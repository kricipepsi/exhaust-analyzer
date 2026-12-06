# T-AUD-89 — G10 fix (Windows Cowork inline, tier 1, 2026-12-06; sourcing T-AUD-88; P002 P014 P051 P085)

Rulings at the start of the row (P002, P014, P085 are internal parameters; the code value decides acceptance):
- P002 ve_pct: wiki 0–100 -> 0–200 (`labs/comlab/wiki/02_lab_input_contract.md:99`). Boosted engines and the
  OBDLab §6.4 steam overshoot read above 100; 200 is the code's sanity cap. Lost: code to 100 (rejects real turbo
  readings).
- P014 intake_air_temp_c: wiki −40..80 -> −40..140 (`labs/obdlab/wiki/OBDLab_KG_Wiki.md:114`; the baseline and
  `_reference` snapshots stay as records). PID 0x0F encodes to 215 °C; heat-soaked IAT above 80 is real. Lost: code
  to 80.
- P051: wiki "~15.5 % ceiling" -> "about 14.7 % in theory, analysers read up to about 16 % at a healthy idle"
  (`labs/gaslab/wiki/03_five_gases_reference.md:70`), per T-AUD-88 (MOTOR 1998, Walker). II-001 gate 16.0 stays.
- P085: wiki W0449 "The only value where INVALID" -> also INVALID in (16, 18] with the sampling-leak signature and
  fuel trim <= 8 % (`labs/gaslab/wiki/05_fault_atlas_part_a.md:89`; code `rule_engine.py` leak branch,
  `validity_gates.triangle_gate`). EF-005 description "outside [14,16]" -> "outside [14,18], or a sampling-leak sum
  in (16,18] with fuel trim <= 8 %" (`labs/comlab/registry/rules/ecu_fault.json`). Its 140-char UI headline now
  ends mid-clause, as before.
- Pin: `labs/comlab/tests/test_t_aud_89_g10_bounds_text.py`.
- Suites: gaslab 280/2, obdlab 556/2, comlab 636, registry 558/5, wired 193.
