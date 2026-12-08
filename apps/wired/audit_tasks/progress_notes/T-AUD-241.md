# T-AUD-241 progress note (Cowork inline, tier 1, 2026-12-08)
From the T-AUD-234 triage (G22/G23 IMPACT DOC).
- OD0377: LLD_OBDLab.md:302 normalized_obd_lambda 1.0 -> None (code sensor_signal_translator.py:151 sets None while frozen; DLD:175 agrees).
- OD0802 + CD1070 (both OBD_VOCABULARY copies, line 507): healthy CO < 0.5 % -> < 0.3 % (wiki W0192; gaslab wiki 11_sources_appendices.md:72 UK MOT idle CO <= 0.30 %; matches training knowledge).
- OD0808 (trim limit -15 to -25 % before P0172/P0175): no edit; no source on either side; ruled IMPACT SOURCE, research in T-AUD-237.
Resync obdlab-docs changed 2, comlab-docs changed 1, moved 0, gone 0.
## VERIFICATION GATE
GATES OK 19; slice: OD0377, OD0802, OD0808 ruled; CD1070 has no root (never flagged).
## Time
about 8 min.
