# T-AUD-91 — G11 fix (Windows Cowork inline, tier 1, 2026-12-06; sourcing T-AUD-90; P005 P009 P012)

Rulings at the start of the row for P009 and P012 (texts; the wiki chain is the deciding value):
- P005 `kg/ecu_fault.json:67` ERR-EF-003: "13.5–14.5 V at 2000 RPM" -> "13.5–14.8 V at 2000 RPM; above 15.0 V
  suspect the regulator" (T-AUD-90 sources).
- P009 `kg/sensor_fault.json:136` ERR-SF-006: "coolant temp > 80 °C" -> "coolant temp ≥ 70 °C" (CW0184 warmed
  threshold 70 °C, catalyst monitor gate TW0118 ≥ 70 °C). Lost: keep 80 (discards valid P0420 at 70-80 °C); 75
  (the other coexisting warmed threshold, `04_horizon_eras.md:97`; the monitor gate is 70).
- P012 `kg/sensor_fault.json:65` ERR-SF-003: "MAF reads low at idle AND ... trim > +15 %" -> "MAF reads low at idle
  with trim only 0 to +8 % that rises by +10 % or more under load, suspect MAF under-report" (CW0434 two-point
  profile, `11_two_point_delta.md:78`). Lost: keep +15 % (that is OW0126 stress-idle contamination; a failed MAF
  never reaches it at idle).
- No other live copies (grep). KG `mechanical_failure_mode` max stays 280 (these are check texts, not headlines).
- Pin: `labs/comlab/tests/test_t_aud_91_g11_texts.py`. Suites: comlab 637, registry 558/5, wired 193.
