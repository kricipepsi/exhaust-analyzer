# Review T-AUD-291 (Cowork; tier 2 data row, Hydrogen lane) — ACCEPT 2026-12-09

## Facts (measured by Cowork, before reading the RESULT)
- Lane run 15:14:19-15:15:58 (gemini-4-hydrogen-medium), exit 0. Promoted into `audit-T-AUD-291`
  (80e44314..80a39f0f): 3 adds, the paths of Files to touch; no D or R line. Note has VERIFICATION GATE, CODE REVIEW
  and ## Time.
- `tiers.py check T-AUD-291` in the worktree: `OK T-AUD-291: 27 documents, A=0 B=0 C=7 D=3 X=17`, exit 0.

## Correction (Cowork ruling, commit 99dc3fd2)
- L0072-L0085 (14 DTC code lists under `library/dtc/generic/` and `library/dtc/manufacturer/`) X -> D. Read by
  Cowork: plain `P0100....Mass or Volume Air Flow Circuit` lists, copied from web pages or PDFs (OCR artefacts such as
  `Mass or V olume Air Flow`); no AI sign (grep for Works cited, image placeholders, project names, "generated": no
  hit). The implementer read R2's "generic headings" sign as covering a list title. After:
  `OK T-AUD-291: 27 documents, A=0 B=0 C=7 D=17 X=3`. Lost alternative: X, which would void code titles that SAE J2012
  defines and a second source can confirm.
- The R2 wording caused it: T-AUD-292 (23 more DTC lists) got a plain-list line before dispatch (commit f9d8bdb4;
  sidecar `### Correction history ###`).
- Remaining X: L0045, L0050, L0054 (project `_INDEX.md` files). C and D rulings read and kept.

Score 2/5. Reviewer: Cowork (data row; no second model per CLAUDE.md step 6).
