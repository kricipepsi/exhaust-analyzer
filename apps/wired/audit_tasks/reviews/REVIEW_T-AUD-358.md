# REVIEW T-AUD-358 — GASLab NORMAL NOx max 100 -> 50 (Windows Cowork, 2026-12-10)

**Verdict: ACCEPT, score 2, t=1/1.** Implementer Opus 5.5 medium headless (session 7f855bae), exit 0, no hand-back.
Commits on `audit-T-AUD-358`: `af7e57fc` (edits + NEW test), `1b9d4ec6` (register), `b9db03b3` (note, RESULT).

## Facts re-derived by Cowork (before the RESULT)
- `git diff 9c94e36f -- labs/gaslab/gaslab labs/gaslab/wiki`: only ontology :101 `max: 50` (comment kept, `; T-AUD-358`),
  wiki :39 `NOₓ ≤ 50 ppm`, :158 `NOₓ ≤ 50,`. NEW `test_t_aud_358_normal_nox` after `test_t_aud_372_normal_o2_band`.
- gaslab `286 passed, 2 skipped, 4 deselected` (P1 + 1); comlab `1002 passed, 5 skipped`; apps/wired `200 passed`.
- Four `CLAIMS OK`; `OK facts`, counts unchanged (CONFIRMED 120, DESIGN_PARAMETER 508, OPEN 1192, PARTLY 267).
- claims.csv: W0406/W0526 `≤ 50`, W1480 `0 – 50`; 6 changed lines only (line endings kept). `git status` empty.
- v7: confidence 114 -> 115; CSV-121 (catalyst_failure oracle, already FAIL on family): VL-001 vacuum_leak 0.85 ->
  EL-001 exhaust_leak, FAIL -> FAIL. Honest delta per R4; matches the rehearsal.

## Second review
Codex gpt-6.2-sol medium, embedded prompt (`recheck/codex/T-AUD-358_prompt.md`), out
`recheck/codex/T-AUD-358_review.md`: **APPROVE WITH CORRECTIONS**, R1/R2/R3/R5/R6 satisfied with quoted hunks; no
crash, wrong value or data loss. Its corrections (R4/R5/criterion 5) ask for evidence the prompt did not embed: the
per-dimension counts and step 5 output (in the RESULT), line endings (6-line diff), commit order (log) and the empty
step 8 (Cowork re-run). All re-derived above: no change needed.

## Follow-ups
- F0276 keeps `conflict CK0538=W0406 CK0547=W0406`: `codeaudit/crosscheck_comlab.csv` rows CK0538/CK0547 still say
  MISMATCH against `< 100`. Row T-AUD-383 (inline).
- Wiki lines 39 and 158 still carry CO 0.1–0.3, O₂ 0–0.35, λ 0.995–1.005 (stale since T-AUD-369/372). Row T-AUD-384.
