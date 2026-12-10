# REVIEW T-AUD-347 (MAF-per-displacement survey, read-only; Cowork 2026-12-10)

**Verdict: ACCEPT, score 2, t=1/1.** Opus 5.5 medium headless. Survey `surveys/T-AUD-347_maf_displacement.md`
(232 lines, Q1-Q6), committed by Cowork (the row made no commit; read-only). Docs row: no second review.

## Facts re-derived
- Six headings Q1-Q6; spot checks hold: `apps/wired/wired/composition.py:536` and `:753` default displacement to 2.0 L
  (`... or 2.0`), a fabricated value when VIN decoding gives none; S019/S020 are the MAF sources (`sources.csv:17-18`).
- Main finding: displacement is decoded by VINLab into the wired `vin_dna` but reaches neither `SessionMetadata`, the
  sanitized payload nor `_Observation`; the build must add that path first.
- Proposal (needs rulings at build authoring): derived pid `maf_per_litre`, LC-003 `lt 0.73`, SF-004 `gt 1.27`; absent
  displacement -> the MAF leg abstains. Open: PARTIAL-confidence decodes (all 306 v7 decodes), BMW 3.0 L dominance
  (259 of 305), the v7 delta not run.

## Next
The tier-3 build is split strictly: (a) carry displacement to the rule engine as unknown-when-absent (no 2.0 default),
(b) the `maf_per_litre` gate on LC-003/SF-004. Registered as T-AUD-356 (existing) scope note and authored after T-AUD-348.
