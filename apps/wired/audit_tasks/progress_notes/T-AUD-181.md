# T-AUD-181 — v1 retirement in registry docs, READMEs and COMLab skills (docs 8/9, inline, Cowork, tier 1)

Branch `fix/T-AUD-181` from `fix/T-AUD-180`.

## Rulings
- REGISTRY_AUDIT and CHEMISTRY_COVERAGE are audits of the v1 state (generated 2026-05-27): one History note each
  under the title, body kept. SCHEMA_V2_SPEC §1: past tense plus the deleting row. REGISTRY_PROGRESS:39 is a
  ledger row (history): no edit. Lost: rewrite the audits.
- proposals/README: a graduated proposal merges into `registry/rules/*.json`.
- apps/wired/trace/README: `USE_V2_REGISTRY` was deleted in T-AUD-148 (grep labs: 0 readers; only
  score_v3_yardstick.py records it as a build-env key and v1_slice_check.py detects it).
- comlab-fusion-consumer skill: flag examples `enable_delta_v2` / `enable_ctxmod` (the live router flags);
  router reader is `route`. "(Pattern: BANK-FUSE.)" names a v1 example (`enable_bank_fuse` is gone, grep 0);
  kept as the lesson's name.
- comlab-python skill: v2 is the only path (no switch).

## VERIFICATION GATE
- comlab 376, registry 558 (5 skipped), wired 193 passed; case_library.html restored; text only.

## Time
Branch reflog: cut 14:37:45; commit time is in the git log.
