# Review T-AUD-289 (Cowork; tier 2 data row, Hydrogen lane) — ACCEPT 2026-12-09

## Facts (measured by Cowork, before reading the RESULT)
- Lane run 15:05:19-15:07:45 (gemini-4-hydrogen-medium), exit 0. Promoted into `audit-T-AUD-289`
  (6d82221e..be1809d4): 3 adds, the paths of Files to touch; no D or R line.
- `tiers.py check T-AUD-289` (re-run by Cowork in the worktree): `OK T-AUD-289: 27 documents, A=0 B=0 C=16 D=2 X=9`,
  exit 0. Every evidence line is verbatim in its document (script-checked).
- Spot checks against D:/4DLab: L0158 (`understanding5gas_frpm-smog-tech-institute.txt`) and L0023 hold no
  publisher, URL or copyright line (grep), so D is right; L0127 `gases/lambda.md` is a Crypton conversion
  (`source: lambda.pdf (Crypton Diagnostic Equipment)`) with a project note at line 35, so X by R2's lower-tier rule;
  L0150 and L0156 ruled X (Works cited + image placeholders; deep-research layout), as suspected in the pilot.
- Note has Assumptions, ## Time, VERIFICATION GATE and CODE REVIEW blocks.

## Consequences for the ruling stage
- X (void as evidence): L0156, L0150, L0125, L0010, L0127, L0152, L0132, L0128, L0139. Four of the five most-cited
  documents are X; the fifth, L0158, is D (counts only with a second A-C source).
- The Crypton originals (L0121-L0123, L0126, L0130, L0131, L0133, L0134) are C; the project re-writes of them
  (L0125, L0127, L0128, L0132) are X. A FOUND on an X re-write is re-checked against its C original.

## Process note
- Cowork committed `LOOP_STATE.md` before `check`, so check failed on the moved master ref; the commit was undone with a
  soft reset (only LOOP_STATE.md, which the fingerprint excludes), check passed, then the commit was redone.
  CLAUDE.md's order (check, then commit LOOP_STATE.md, then promote) holds.

Score 2/5. Reviewer: Cowork (data row; no second model per CLAUDE.md step 6).
