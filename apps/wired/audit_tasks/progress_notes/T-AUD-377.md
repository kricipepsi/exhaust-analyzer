# T-AUD-377 progress note

## Readiness
(a) Starting state matches: `git status --porcelain` printed nothing; branch `audit-T-AUD-377`; HEAD
`6de5f1d17ff8c0812dc3327413403691215a5e67`; Counter `{('OPTIMAL_HEALTH','insufficient_evidence','0.0','0.35'): 18,
('OPTIMAL_HEALTH','insufficient_evidence','0.0','0.3'): 2}` = 20 rows, matches P0 (16+CSV-068+YAML-CSV68 at 0.35, 2 at 0.3).
Preconditions printed `checked`, no `MISSING`.
(b) Test fails for intended reason: N/A (read-only survey, no test). Expected failure to measure is P1 (NF-002 at 0.96 vs
oracle max 0.35).
(c) Independent expected value: from P0, every no_fault oracle expects code `OPTIMAL_HEALTH`, state
`insufficient_evidence` (scorer maps `is_fault_detected=False` to that, `run_suite.py:160-161`), conf <= 0.35 or 0.3.
(d) No contradiction: `apps/wired/v7/runs/` is gitignored (`.gitignore:58`), so the suite run does not break
Verification step 2.
(e) Teach-back: I write a survey with sections Q1-Q4 that measures engine output on the 20 no_fault oracles, traces the
confidence path, quotes the scorer, and lists wiki/doc claims about healthy code and confidence. The decisive checks are
`grep -n '^## Q'` printing four headings and `git status --porcelain` showing only the three new files.

## Assumptions worked past
- Q2 asks for "one OPTIMAL_HEALTH case of Q1". Q1 has none (count 0). I quoted the code path and used the only
  `OPTIMAL_HEALTH` verdict in the full run (CASE-043, an `invalid_input` oracle) as a live example. SOFT: the reviewer
  can see this from the Q1 count. No blocker JSON was written, because no stop applied.
- The Q2 probe wraps shim helpers in-process (monkeypatch in a `-c` script). No file changes. `PYTHONDONTWRITEBYTECODE=1`.
- I ran `git log -S"0.35"` (read-only) to try to settle the band origin. It did not settle it, so the item stays `OPEN:`.

## Findings (pointer)
See `surveys/T-AUD-377_no_fault_confidence.md`. no_fault 0/20: NF-001 17, NF-002 2, SF-002 1, OPTIMAL_HEALTH 0.
19 cases fail code and confidence together. The C9 lift gives NF-001 1.0 above its 0.93 ceiling on 9 cases (T-AUD-364).

## VERIFICATION GATE
- Step 1 `grep -n '^## Q' apps/wired/audit_tasks/surveys/T-AUD-377_no_fault_confidence.md` → `11:## Q1`, `71:## Q2`,
  `149:## Q3`, `175:## Q4`. PASS.
- Step 2 `git status --porcelain` → the survey and the note as `??`. The RESULT is written after this run and is
  re-checked in the RESULT. Nothing else. `apps/wired/v7/runs/` is gitignored. PASS.
- Previous decisive failure absent: none (new survey). The branch is unchanged (`audit-T-AUD-377`), and HEAD is unchanged
  at `6de5f1d1`.

## CODE REVIEW
- No code changed (R2). I checked every `path:line` in the survey against `sed -n`/`grep -n` output and fixed 12 drifted
  anchors before finishing. Every numeric value in the survey was printed by a command quoted there. There is one
  `OPEN:` item: the origin of the 0.35/0.3 band. It arrived with the initial import `8463d217`, so it can be settled
  only from the pre-import history.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → finish | 2026-12-10T09:28:28Z | 2026-12-10T09:35:03Z | 6.58 | ABSENT (no context meter readable from the session) |
