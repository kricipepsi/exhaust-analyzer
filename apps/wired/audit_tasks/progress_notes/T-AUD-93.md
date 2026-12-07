# T-AUD-93 — G13 fix (Windows Cowork inline, 2026-12-06; ruling T-AUD-92; P103 P104 P105)

Re-tier: registered as the G13 fix (tier 2 by test surface); the values were fixed by the ruling, so Cowork did it
inline (dispatch cost more than the work). Second-model review kept.
- Code: `labs/dtclab/dtclab/core/historical_context_classifier.py` idle `load < 25` -> `< 30`, load fault
  `load > 45` -> `> 70`; `labs/dtclab/dtclab/core/freeze_frame_extractor.py` `abs(iat - ect) > 30` -> `(iat - ect) > 30`.
- Vocab and doc copies: `labs/dtclab/docs/DTC_VOCABULARY.md` §9/§12.3, `labs/dtclab/docs/DLD_DTCLab.md`,
  `labs/comlab/docs/Vocabulary/{DTC,OBD}_VOCABULARY.md`, `labs/semantic/vocabul/{DTC,OBD}_VOCABULARY.md`, comments
  in `dtclab/schemas/{vocabulary,freeze_frame}.py` and `comlab/schemas/vocabulary.py`. Generated graph caches
  (`labs/dtclab/graph/`) left as records.
- Tests: conftest oracle; boundary tables and load-fault cases moved above 70; combinatorial and pipeline load 65 ->
  75; bias test "ECT higher than IAT" now expects False (IAT 40, ECT 88, hot soak); regression `case_02` (P0300 +
  P0171 at 3200 rpm, load 55) expected HFC HISTORICAL_LOAD_FAULT -> UNKNOWN (inputs kept: 55 % is cruise per TW0033).
  New pins: loaded idle 27 % -> IDLE; cruise 55 % at 2500 -> UNKNOWN.
- No COMLab or wired code outside the schemas reads the enum or the flag (grep), so no verdict moves.
- Suites: dtclab 592, comlab 637, registry 558/5, obdlab 556/2, gaslab 280/2, wired 193.
- Second review: DeepSeek ds-flash APPROVE (`recheck/codex/T-AUD-93_review.md`). Commit 1255907 on `fix/T-AUD-93`.
