# REVIEW T-AUD-325 (inline, Cowork; tier 1)

**Verdict: ACCEPT, score 1, t=1/1.** Phase 7 fix, operator decision 2026-12-09 ("drop trim terms", S019): CT-002
(`registry/rules/cam_timing.json`) loses its only OBD term (`stft_b1 >= 2.0` SUGGESTIVE); its description now says
it carries no trim evidence. CT-002 still fires on VVT_FAILURE (GATING) + TIMING_RETARDED (SUGGESTIVE) chemistry.

- Scope cut (recorded, not silent): CT-004 keeps its negative trim terms for now. They are CT-004's only
  discriminator against CT-002 (advance vs retard); deleting them makes CT-004 an undifferentiated duplicate, so it
  needs a replacement discriminator first (row T-AUD-326). CT-008 is parked with CF-004 (T-AUD-323): its own case
  MECH-004 records CO2 12.8 % and O2 1.8 %, against the S032 fix values.
- Test: `test_ct002_stft_suggestive` -> `test_ct002_no_trim_evidence` (asserts no trim term, names the anchors).
  comlab 972 passed, 5 skipped (no case outcome changed); apps/wired 249 passed; case_library.html restored.
- Register: hand re-key (`recheck/scratch/phase5/rekey.py`, from `git diff -U0`): line 31 re-hashed, candidates
  K2345-K2347 gone, exactly CK0306/CK0307 dropped; CLAIMS OK (773, 833). Verdicts -> retired.csv, 2 crosscheck rows and
  2 RULINGS rows removed (`retire.py`). facts check OK (CONTRADICTED 16); crosscheck 0 ERROR; VERDICTS OK.

- Second review: Codex gpt-6.2-sol APPROVE WITH CORRECTIONS (`recheck/codex/T-AUD-322-325_review.md`, one embedded prompt for T-AUD-322/324/325). 2 Low upheld (tests could pass vacuously: CT-002 lookup, NS-002 stft range); correction 1 ee008592, comlab 972 passed.
