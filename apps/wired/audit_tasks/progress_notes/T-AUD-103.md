# T-AUD-103 — COMLab docs suspects triage (Windows Cowork inline, 2026-12-06)

- 34 `suspect` rows of `labaudit/comlab_docs_claims.csv` triaged in `codeaudit/docs_suspect_triage.csv`
  (generator `recheck/T-AUD-103/make_triage.py`); fix groups G16-G21 added to `codeaudit/FIX_PLAN_MISMATCH.md`.
- Measured from code: DTCRoutingTag 17 (dtclab, comlab), O2FailureMode 4, UpstreamO2Type 5, FaultFamily 12,
  FaultFamilyLit 16 (`kg.py`, `response.py`); registry `bonus_on_dtc_match` max 0.3 (104 rows).
- Classes: G16 DOC 3, G17 WIKI 9, G18 DOC 2, G19 CODE 2, G20 operator 8, G21 SOURCE 2; closed 8 (COVERED 4,
  NOT_SAME 1, ROUND 3). Rows registered: T-AUD-133..138.
- DISPUTE raised to the operator in chat (2026-12-06): TW0020 "3 drive cycles to confirm" vs OBD-II two-trip
  detection (2); W1128 light-off "~400 °C" vs the usual 250-300 °C. Both go to T-AUD-137 for firecrawl sources.
