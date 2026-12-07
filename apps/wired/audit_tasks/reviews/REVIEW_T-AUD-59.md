# REVIEW T-AUD-59 — OBDLab MISMATCH triage (Cowork inline, tier 1)

Date: 2026-12-06. Branch `fix/T-AUD-59` from `fix/T-AUD-58`. Data/docs row: no second review.

## Facts measured

- `triage_check.py --input triage_input.csv --sheet mismatch_triage.csv --wiki <7 registers> --first P001 --last P107`
  → `TRIAGE OK mismatch_triage.csv rows 107`; classes IMPACT 64, NOT_SAME 12, ROUND 10, TIER 21.
- Diff: P002 and P014 changed only in `n_locations`, `code_claims`, `locations` (both files); P106, P107 appended;
  no other row changed.

## Rulings

- **P106 (RK0014) IMPACT / CODE, G1a.** Wiki §11.1 (`labs/obdlab/graph/v1_baseline/OBDLab_KG_Wiki.md:471`) maps
  0.51–0.59 V to STOICH_RICH_SIDE, lambda 1.00; `o2_normalizer.py:31` ends the stoich zone at 0.50 V and maps every
  higher voltage to lambda 0.95 (`:140`, `:238`). The lambda feeds the COMLab perception check
  (`fault_atlas_router.py:346`). A narrowband cell switches steeply at lambda 1, so the wiki band agrees with the
  physics; the code is the side to fix.
- **P107 (RK0062) IMPACT / CODE, new G15.** `ve_engine.py:50` uses VE > 90 %; its comment cites wiki §6.4, which says
  > 85 % (`OBDLab_KG_Wiki.md:241`), and `comlab/schemas/vocabulary.py:351` also says 85 %. The flag routes to
  ERR-SF-008 (`fault_atlas_router.py:114`). Design value: a Cowork ruling row, no sourcing row (same as G12).
- **RK0087, RK0088, RK0204**: same quantity and value as P002 (ve_pct 0–200) and P014 (IAT max 140); both fix the
  WIKI side, so the OBDLab copies are added to `locations` only.

Verdict: ACCEPT, score 97.
