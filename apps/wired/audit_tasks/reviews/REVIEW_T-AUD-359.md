# REVIEW T-AUD-359 (paper fuel screen; Cowork 2026-12-10)

**Verdict: ACCEPT, score 2, t=1/1.** Opus 5.5 medium headless. Commit 6d15ac5b on `audit-T-AUD-359`. Data row, no
code: no second review.

## Facts re-derived
- `local_ruling/papers_fuel.csv`: 229 rows; petrol 97, unknown 50, mixed 44, nonpetrol 38 (Verification step 1 re-run).
- The paper sweep corpus is not petrol-screened: 82 of 229 papers are mixed or non-petrol, 50 unknown.
- Merged sources: S090-S097 on petrol papers; S098 (P0218) mixed, its verdict W0192 quotes a petrol-car limit: stays.
- Hand-back B26 (soft CONTRADICTION): P0040's only test fuel is E10 (petrol under R1); my T-AUD-349 ruling set CK0592
  OPEN from the paper's title. Registered T-AUD-371 (re-check CK0592 on P0040's fuel table; restore PARTLY if it holds).
- Follow-up use: a later paper ruling should read `papers_fuel.csv` and skip `mixed`/`nonpetrol` papers unless the
  quoted row is petrol (as R4 did by hand).
