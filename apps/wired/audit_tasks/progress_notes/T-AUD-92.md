# T-AUD-92 — G13 ruling (Windows Cowork inline, 2026-12-06; DTCLab load bands and IAT-ECT bias, P103 P104 P105)

The code follows `labs/dtclab/docs/DTC_VOCABULARY.md` §9 (`:270-271`) and §12.3 (`:367`); the wiki
(`wiki/00_INDEX.md:120` TW0033, `wiki/02_freeze_frame_validity.md:49` TW0108, `:132` TW0135) states other values.
No COMLab rule branches on the context enums or the flag yet (`comlab/schemas/vocabulary.py` only names them), so
the change moves no verdict; it fixes what DTCLab reports.
- P103 HISTORICAL_LOAD_FAULT `load > 45` (with RPM > 2000) vs TW0033 high-stress CLV > 70 %. Choice: `> 70`. COMLab
  reads the enum as a high-load fuel-delivery context; 55 % CLV at 2500 rpm is ordinary cruise (TW0108 band 30-70 %
  is light-to-moderate cruise). Fix side: code + vocab §9. Lost: keep 45 (classes cruise as high load).
- P104 HISTORICAL_IDLE_FAULT `load < 25` (with RPM < 1000) vs TW0108 idle/light cruise CLV < 30 %. Choice: `< 30`.
  TW0506 puts unloaded curb idle at 5-25 %; A/C and alternator load at the same rpm lift CLV to 25-30 %, and the
  fault keeps its idle context. The RPM < 1000 term still excludes light cruise. Fix side: code + vocab §9. Lost:
  keep 25 (loaded idle -> UNKNOWN).
- P105 ff_iat_ect_biased `|IAT − ECT| > 30` at RPM 0 vs TW0135 signed `IAT − ECT > 30`. Choice: signed. A key-on
  after a hot soak (ECT 88, IAT 40) is normal and the absolute form flags it. Lost: absolute form, which also catches
  an ECT reading high at cold soak; at RPM 0 a hot soak and a cold soak cannot be told apart from these two values,
  so that case needs its own signal (not registered: no reader of the flag exists). Fix side: code + vocab §12.3.
- Fix row T-AUD-93: tier 2 (three comparisons, the vocab rows, the conftest oracle `tests/conftest.py:145-147`,
  boundary tables in `tests/unit/test_historical_context_classifier.py` and the bias cases in
  `tests/unit/test_freeze_frame_extractor.py`); dtclab suite green, COMLab suites unchanged.
