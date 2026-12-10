# Review T-AUD-397 (Opus 5.5 medium headless, tier 2) — ACCEPT 2026-12-10, score 2, t=1/1

## Facts (branch audit-T-AUD-397: 175d3e11 fix, a2d987d0 register, 22ed0bbc docs; base audit-T-AUD-396 7897434c+)
- Diff matches R1: `_perception_guarded(pr)` (dict and object) and `return None` in the `perception` branch of
  `_resolve_single_source` after `pr is None`. Pins: `test_oil_cases.py` MW-008 SF-002 -> CF-001 (the two named in
  Files to touch). NEW test red on base `2 failed, 2 passed` (guarded cases returned 0.18), `4 passed` after.
- Re-run by the reviewer: comlab `1027 passed, 5 skipped`; apps/wired `205 passed`; apps/ui `138 passed`; counts
  fault_family 91 -> 93, others unchanged; step 4: 9 fault_code changes, all FAIL -> FAIL (CSV-100, EXT-216
  SF-002->MF-001; EXP-N014, EXP-N018, MECH-001, case_044 SF-002->CF-001; EXP-N005 SF-001->CF-001; EXP-N002,
  case_001 EF-001->MF-002), `compared 314`; equal to the authoring simulation. Register: resync moved 54 comlab;
  four `CLAIMS OK`; `OK facts`; `git status` clean.

## Second review (Codex gpt-6.2-sol medium, embedded prompt)
First call `recheck/codex/T-AUD-397_review.void1.md`: bare `APPROVE`, no cited check: void. Re-asked once with
"one line per ruling and criterion, cited": `recheck/codex/T-AUD-397_review.md` APPROVE; R1, R2 and criteria 1-4
cited against the embedded diff. Its two "absent from the record" points (red on base, empty step 7) are covered by
the facts above.

## Rulings
- fault_family 91 -> 93 accepted (authoring sidecar): a suppressed comparison is no evidence; the new winners
  CF-001/MF-001 are the router-lift order of T-AUD-398.
