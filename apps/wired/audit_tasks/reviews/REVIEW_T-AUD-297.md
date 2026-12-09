# Review T-AUD-297 (Cowork; tier 2 data row, Hydrogen lane) — ACCEPT 2026-12-09

## Facts (measured by Cowork, before reading the RESULT)
- Lane run 15:34:00-15:35:28 (gemini-4-hydrogen-medium), exit 0. Promoted into `audit-T-AUD-297`: 4 adds, the paths
  of Files to touch; no D or R line. Note has VERIFICATION GATE, CODE REVIEW and ## Time.
- `ruling.py check T-AUD-297`: `OK T-AUD-297: 23 claims, CONFIRMED=1 PARTLY=17 CONTRADICTED=0 OPEN=5`, exit 0
  (every quote verbatim; R3 tier rules enforced).
- All 23 read. CONFIRMED: CK0047 (lambda 0.95, L0681 narrowband saturation below 0.95). OPEN 5 (CK0018, CK0029,
  CK0469, CK0592, CK1492): the cited lines give another quantity or condition; notes say which.
- 14 COMLab literals CK1480-CK1534 equal Huang et al. 2022 (Science Advances, L0665) Table 1 values for LPG taxis:
  PARTLY by R3 (NON-PETROL). The code took its fault deltas from an LPG fleet study.

## Leads for the fix stage (no correction here)
- CK1494 `labs/comlab/comlab/config/proposals/entries.yaml:453` HC delta +297 % ("catalytic converter melting"):
  L0665's TWC row reads HC 131 %, CO 211 %, NO 178 % (`zot__SVGVMBJ2.md` lines 210-232); 297 is not in the paper.
  The code value has no source found.
- The CK1480-CK1534 block rests on LPG vehicles only: a petrol source is owed, or the values are DESIGN_PARAMETER.

Score 2/5. Reviewer: Cowork (data row; no second model per CLAUDE.md step 6).
