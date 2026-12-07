# T-AUD-95 — G14 ROUND batch align (Windows Cowork inline, 2026-12-06)

Each pair's gap sits inside measurement tolerance; one side aligned per the triage, tolerance cited.
- P001 wiki `total_trim_correction_delta` −200…+200 -> −200…+198.4 (J1979 trim PID max +99.22 %), `wiki/02_lab_input_contract.md:95`.
- P013 wiki backpressure low-idle STFT "≈ 0" now names the healthy |trim| ≤ 5 band (`wiki/11_two_point_delta.md:79`).
- P039 KG vacuum "17-22 inHg" -> "18-22 inHg", 8 locations (cam_timing 4, lean_condition 1, mechanical_wear 3); gauge ±1 inHg.
- P043 crank floor "below 10.0 V" -> "below 9.6 V" (`kg/non_starter.json` ×2, `global_fault_registry.json`
  lean_no_start_weak_spark). The ignition-switch "momentary drop below 10.0 V" text (`non_starter.json:136`) is a
  different claim and stays.
- P052 II-001 description "~16% theoretical ceiling" -> "exceeds 16 % (theory about 14.7 % for petrol; analysers
  read up to about 16 % at a healthy idle)" (T-AUD-88 sources).
- P059 NF-002 CO2 GATING `ge 14.6` -> `14.5` (= NF-001, wiki 14.5). Corpus changed 0 of 314.
- P060/P061 NF-001/NF-002 O2 `le 0.5` kept: rehearsal at 0.35 moved healthy `case_028` (O2 0.4) NF-001 -> EF-004
  (accuracy 223 -> 222). The 0.15 gap is inside the ±0.20 O2 noise floor (CW0458). Lost: 0.35.
- P068 LC-001 description ">= 1.05" -> "> 1.05". P075 ERR-LC-011 headline "lambda > 1.02" -> "lambda ≥ 1.0" (W0421).
- Corpus (`recheck/T-AUD-95/dump_corpus.py`, before/after): changed 0 of 314, accuracy 223 = 223. Suites: comlab 639,
  registry 559/5, wired 193. KG headlines max 280.
- Second review: DeepSeek APPROVE WITH CORRECTIONS (`recheck/codex/T-AUD-95_review.md`): the vacuum pin compared
  a real en dash against the stored `\u2013` escape and could not fail. Confirmed (shell heredoc halved the
  backslash); fixed to read decoded JSON; a mutation back to 17 now fails the pin.
