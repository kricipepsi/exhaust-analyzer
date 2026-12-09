# Review T-AUD-290 (Cowork; tier 2 data row, Hydrogen lane) — ACCEPT 2026-12-09

## Facts (measured by Cowork, before reading the RESULT)
- Lane run 15:09:49-15:12:16 (gemini-4-hydrogen-medium), exit 0. Promoted into `audit-T-AUD-290`
  (bee8055a..cc9cdac9): 3 adds, the paths of Files to touch; no D or R line. Note has VERIFICATION GATE, CODE REVIEW
  and ## Time.
- `tiers.py check T-AUD-290` in the worktree: `OK T-AUD-290: 27 documents, A=1 B=2 C=17 D=3 X=4`, exit 0.
- All 27 rulings read against their reason and evidence. B: L0018, L0019 (Denton, Advanced Fault Diagnosis,
  Elsevier/Butterworth-Heinemann). X: L0145 (AI summary with bracketed citations), L0011, L0017, L0032 (project
  `_INDEX.md` files). D: L0015 (ad banner only), L0035, L0037 (no publisher, no URL).

## Correction (Cowork ruling, commit ae0a2cac)
- L0157 `various/plini3.txt` A -> C. Its text is a Toyota technician training course ("EMISSIONS #2 - EMISSION
  ANALYSIS", `© Toyota Motor Sales, U.S.A., Inc.`), not a service manual or bulletin. A (OEM) and C (trade training)
  both fit; R2 takes the lower tier. After: `OK T-AUD-290: 27 documents, A=0 B=2 C=18 D=3 X=4`. Lost alternative:
  A, which would rank general training rules with OEM specifications.

Score 2/5. Reviewer: Cowork (data row; no second model per CLAUDE.md step 6).
