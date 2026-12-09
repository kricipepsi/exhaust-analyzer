# REVIEW T-AUD-330 (inline survey, Cowork; tier 1; no code)

**Verdict: ACCEPT (survey + ruling), score 1, t=1/1.** Question: CASE-015 (index 0.71) and CSV-122 (0.701), labelled
`catalyst_failure`, left that family when C2 moved to the S037 edge > 0.75 (T-AUD-328). Which one is wrong, the label
or the data?

Evidence (`apps/wired/v7/data/cases_petrol_v7.csv`, `csv.DictReader`, 2026-12-09):
- Both are synthetic (`provenance_flags_json` "synthetic"; source `cases/cases_petrol_master_v5.csv`).
- Their own notes say the catalyst works: CASE-015 "Gas clean (cat working); LTFT=+14% betrays upstream mechanical
  wear; downstream O2=0.65V steady (cat functional)"; CSV-122 "3-way cat masking ring blow-by; gas perfect; trims
  betray engine wear".
- The whole Catalyst_Masking class shares the conflict: CSV-121 (0.801) "Tailpipe clean (cat doing work)", EXT-232
  (0.831) "Catalyst_Masking_LTFT_Elevated_Gas_Clean", EXP-N008 (no index) "cat masks pre-cat HC"; all labelled
  `catalyst_failure`.

Ruling: the S037 edge stands. An index of 0.70-0.71 passes, which agrees with "cat functional". The label is wrong:
in these cases a working catalyst masks an engine fault (wear, ring blow-by, oil burn). The cases with an index above
0.75 (CSV-121, EXT-232/233) carry a failing-catalyst index while their notes say the catalyst works, so their data is
inconsistent too. Successor: row T-AUD-332 (the Catalyst_Masking class: expected family and index values). No corpus
row was edited here. Lost: lowering the C2 edge to 0.70 to keep the two verdicts (it would call failure on catalysts
that the cases themselves call functional).
