# Review T-AUD-313 (Cowork; tier 3, Opus 5.5 medium headless) — ACCEPT 2026-12-09

## Facts (before the self-report)
- Branch `audit-T-AUD-313` (from audit-T-AUD-312): 9eddd93a facts.py + FACTS.csv + FACT_MEMBERS.csv, 9d7326f7 note
  and RESULT; tree clean after the run.
- `facts.py check`: `OK facts: 2108 facts, 3830 claims; domain code claims 947 each in one fact; status CONFIRMED 74,
  CONTRADICTED 98, OPEN 1687, PARTLY 249`. ruff clean.
- Re-derived joins: MATCH CK0002=CW0429 -> both F0001; MISMATCH CK0129=CW0184 -> both F0049, `conflict`
  `CK0129=CW0184`; same_as RK0018 -> W0079 -> both F0034.
- Fact sizes: 1423 singletons; largest F0556 (59 claims: "operating envelope model years 1990-2010" in every
  register), F0049 (28: the warm-engine ECT gate ~70 degC; CK0129 codes 75, flagged as conflict). Joins follow the
  registers' own `same_as` and the crosscheck; no wrong join seen in the two largest.
- 9 facts `verdicts disagree` -> OPEN; 33 facts carry a conflict; 19 of them have a non-OPEN status (the fact's value
  is ruled; the conflicting code copy is the fix target in phase 7).

## Hand-back (B20)
Two soft findings, both upheld as author errors: P0/P1 4337 (true 3830, the class sum) and "7 files" (6). Task file
corrected after the run; the script prints measured counts.

## Second review (Codex gpt-6.2-sol medium, `recheck/codex/T-AUD-313_review.md`, APPROVE WITH CORRECTIONS)
Six findings, each on a constructed input; re-derived on the real inputs (Cowork, python over the R1 files):
- extra `claims_*.csv` file joins (glob): 4 files today, R1 names them; no effect. Not acted.
- dangling `wiki_claim` on a CODE_ONLY row not checked: 0 dangling ids on any row today. Not acted.
- duplicate claim id across registers: 0 duplicates. Not acted.
- duplicate verdict rows: 0; `check_verdicts.py` already fails on a duplicate. Not acted.
- `F10000` sort order: 2108 facts. Not acted.
- corrupt FACT_MEMBERS header -> KeyError before the FAIL line: still exits non-zero. Not acted.
None gives a wrong value or loses data on the inputs that exist; hardening for imagined inputs is out (rule 3).

Score 2/5 (tier 3 row; one soft hand-back from the author). Reviewer: Cowork + Codex (second model).
