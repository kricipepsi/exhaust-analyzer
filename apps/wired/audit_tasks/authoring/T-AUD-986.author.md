# T-AUD-986 — authoring sidecar (Windows Cowork, 2026-12-19, pre-authored for the overnight run)

Input: ledger row T-AUD-986 (split per layer as the row asked): 986 UI, T-AUD-1027 v7 loader, T-AUD-1026 composition
and schema. Tier 2 each (re-tiered 3 -> 2 after the split). Lane gemini-4-neon-medium. Survey:
`recheck/scratch/preauth_20261219/survey_ui_docs.md` §1 (HEAD 841ee862).

### Verified context ###
1. All ledger sites at their lines on HEAD: app.py:108,114,115,708,711,717,893,899,900; ui_payload.py:547,583,589,
   1150,1222; composition.py:119,409,410,625,626,708; ingestion.py:205,206,367; load_corpus.py:149,231.
2. No reader: no hit in integration_shim.py or rules/*.json; probe T-AUD-672/D13 prints `NOREPRO D13`;
   registry test_t_aud_672_d13.py `2 passed`.
3. Repo-wide grep: 31 files, incl. v3/ (history), audit traces, codeaudit CSVs, the v7 corpus CSV header.
4. Suites at 841ee862: ui `171 passed`; wired `327 passed`.

### Rulings and the tradeoff that lost ###
- Remove, not name a reader. Lost: a catalyst rule reading the Mode $06 margin or the pre/post deltas (new domain
  thresholds with no quoted source). Layer order UI -> loader -> composition/schema, so no layer sends a key the next
  one no longer accepts.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | base hits in app.py, ui_payload.py, tests (fact 1) |
| step 2 | DEFERRED | NEW; keys absent |
| step 3 | RAN | `171 passed` |
| step 4 | RAN | `327 passed` |
| step 5 | DEFERRED | empty after the commits |

### Exclusivity ###
apps/ui app.py, ui_payload.py, ui tests. Not with T-AUD-712 (app.py) or T-AUD-858 (ui test re-pins).

### Progress hook ###
T-AUD-986: three unread catalyst inputs removed from the UI (layer 1 of 3).

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
