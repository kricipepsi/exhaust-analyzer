# REVIEW T-AUD-383 — crosscheck CK0538/CK0547 -> MATCH (Windows Cowork, inline, 2026-12-10)

**Verdict: ACCEPT, score 1, t=1/1.** Follow-up of T-AUD-358 (its RESULT "Remaining risks").
- `codeaudit/crosscheck_comlab.csv` CK0538 (no_fault.json:46) and CK0547 (:153): `wiki_value` `< 100` -> `≤ 50`,
  verdict MISMATCH -> MATCH, note appended. 2 lines changed, line endings kept.
- `facts.py build`: F0276 `conflict` `CK0538=W0406 CK0547=W0406` -> empty; status stays PARTLY (RULINGS CK0538: the
  sources say "near 0 ppm", no number). Counts unchanged. Four `CLAIMS OK`, `OK facts`.
- Not changed: RULINGS.csv. CK0547's CONTRADICTED verdict is stale (it attacked the old 300 ppm), as the CK0538 ruling
  already records; it does not change the fact status.
