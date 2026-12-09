# REVIEW T-AUD-351 (ignition_fault FIX slice + comlab wiki CW0103; Cowork 2026-12-10)

**Verdict: ACCEPT, score 2, t=1/1.** Opus 5.5 medium headless. Commits fcdd6e46, a0a4909d, a4005ee9 on
`audit-T-AUD-351` (base 2968665f).

## Facts re-derived (before the RESULT)
- Rule diff: IF-001 shrtft1 `ge 5.0` -> `ge 10.0` (S030), edited by hand (the file does not round-trip json.dumps);
  wiki `labs/comlab/wiki/02_lab_input_contract.md` `> +5 %` -> `> +10 %` (CW0103); nothing else.
- Verification re-run: comlab `995 passed, 5 skipped`; apps/wired `200 passed`; 4x CLAIMS OK; facts OK (CONFIRMED
  113 -> 114, PARTLY 272 -> 271); corpus 0 of 314 cases differ; tree clean.
- No hand-back.

## Second review
Codex gpt-6.2-sol medium, full embedded diff (`C:/4DApp/recheck/codex/T-AUD-351_review.md`): APPROVE WITH CORRECTIONS.
- F1 crosscheck CK0410 note still names `≥ 5.0` / `> +5`: declined. The note column is append-only history; the
  `T-AUD-351: now >= 10.0` suffix records the change, as CK0310 (T-AUD-339) and CK0352 (T-AUD-346) do. Value columns
  are correct. No wrong value, crash or data loss.
