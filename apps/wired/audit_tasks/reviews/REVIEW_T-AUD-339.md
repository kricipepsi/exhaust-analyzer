# REVIEW T-AUD-339 (inline, Cowork; tier 1)

**Verdict: ACCEPT, score 1, t=1/1.** Phase 7 FIX slice for cam_timing.json (RULINGS dispute FIX):
idle NOx floors dropped from CT-003 (< 80), CT-007 (< 80), CT-008 (< 40) and from CT-002's description
(CK0304/0309/0334/0342; S028: healthy warm-idle NOx is about 0 ppm, so no floor separates a fault; no under-load NOx
input exists); CT-003 stft_b1 >= 2.0 -> >= 10.0 (CK0310; S030 normal band +/-8-10 %). Lost: 8.0 (inside the band's
upper end).

- Commits on audit-T-AUD-339 (from audit-T-AUD-337): 572e3912 (rules; NEW `test_no_idle_nox_floor_and_ct003_stft_edge`,
  fails on the base rule file), bd1e7bfe (register: resync from fb1acc66, 120 moved, 2 changed, 6 gone; K2485, a
  NON_DOMAIN wiki_ref line the diff paired with a deleted twin, restored by hand on its surviving line 313;
  CK0304/0309/0334/0342 retired; CK0310 CONFIRMED; the CK0309 ruling re-anchored to CK0487 (MW-007 nox, same fact
  F0250) so the fact keeps its PARTLY ruling for slice T-AUD-340; facts OK, CONTRADICTED 4), 5af044c5 (correction 1).
- Measured: comlab 983 passed, 5 skipped; apps/wired 261; apps/ui 138. v7 corpus fault_family 87 -> 89, fault_code
  170 -> 172 (`recheck/scratch/t339_after.txt`): CASE-018 and EXT-210 (synthetic, expected CT-007) were won only
  through CT-007's idle NOx row and now go to CF-001 (its broad CO2 row is slice T-AUD-346). Honest delta.
- Second review: Codex gpt-6.2-sol APPROVE WITH CORRECTIONS (`recheck/codex/T-AUD-339_review.md`): 1 Low upheld (the
  test named three rules, not all); correction 1 checks every rule; comlab 983 passed.
