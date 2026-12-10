# Review T-AUD-393 (Opus 5.5 medium headless, tier 2) — ACCEPT WITH CORRECTIONS 2026-12-10, score 2, t=1/1

Corrections in T-AUD-395 (inline, Cowork, same branch).

## Facts (branch audit-T-AUD-393, commits 7575f9e1 feat, f1780145 docs; base audit-T-AUD-358 7c1b8c80)
- Diff matches R1-R4: `SessionMetadata.engine_displacement_liters` (gt 0, le 10) and the `vehicle_dna` path;
  `_build_metadata` (real decode only, confidence NONE excluded); sanitized payload `metadata`; `_PID_DISPATCH`
  `maf_per_litre` -> `derived`; `_resolve_derived` + pure `_maf_per_litre`. No default litre (`or 2.0` count 0 -> 0).
- Re-run by the reviewer: comlab `1023 passed, 5 skipped` (1015 + 8 NEW); apps/wired `203 passed` (200 + 3 NEW);
  apps/ui `138 passed`; v7 counts equal the base (fault_family 91, fault_code 156, state 8, confidence 111,
  perception_gap 75, demotion 5); step 4 `compared 314`, no moved case; `git status` clean.
- Red on base recorded in the note for all three NEW files (AttributeError / KeyError lines).
- Live probe, `_build_metadata` over the 314 corpus VINs: 3.0 L 259, 0.6 L 19, 1.5 L 17, 2.0 L 10, None 9 (8 decode
  errors -> fallback, 1 decode 0.0 L); equals survey T-AUD-347 Q4.

## Second review (Codex gpt-6.2-sol medium, embedded prompt): APPROVE WITH CORRECTIONS
`C:/4DApp/recheck/codex/T-AUD-393_review.md`. Re-derived:
1. Decoded displacement > 10 L aborts ingestion (SessionMetadata le 10). CONFIRMED on the wired path (VINLab emits any
   positive float); the vehicle_dna path cannot exceed (COMLab VinDNA has le 10 itself). Fixed in T-AUD-395.
2. float() before the confidence test raises on a non-number. Unreachable today (VINLab emits a float), fixed in the
   same three lines (T-AUD-395).

## T-AUD-395 (inline correction)
`_build_metadata`: displacement only when confidence != NONE and the value is an int/float in (0, 10.0]; else None
(the MAF leg abstains). Two NEW tests (red on 393's code: `2 failed, 3 passed`); apps/wired `205 passed`; v7 counts
unchanged; ruff clean. Lost alternative: clamp to 10.0 (an invented value).
