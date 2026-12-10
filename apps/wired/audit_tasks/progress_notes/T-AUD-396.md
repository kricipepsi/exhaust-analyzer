# T-AUD-396 progress note

## Readiness
- (a) Starting state matches: `git status --porcelain` empty; branch `audit-T-AUD-396`; EXT-216 CSV row prints the P0 values
  (hc 650, co 5.5, co2 11.0, o2 0.2, lambda 0.82, STABILIZED_IDLE, `["P0172"]`, MIL true, ff coolant 45.0, CL, trims -25.0).
  Preconditions print `checked` with no `MISSING`. Corpus run `20261210_140905` EXT-216: SF-002 / sensor_fault / 0.95,
  abstained True, reason margin, sibling RM-006 rich_mixture 1.0 — matches P1.
- (b) No test: read-only survey (Tier 2). The "failure" under study is EXT-216 FAIL (fault_family/fault_code/state) in run 20261210_140905.
- (c) Decisive expected value derived independently: P0 lambda 0.82 is far below a stoichiometric window, so a
  stoichiometric-chemistry state should not be assigned; the survey checks what GASLab actually assigns.
- (d) No contradiction or missing decision; R1-R3 fix every choice.
- (e) Teach-back: I write a survey with sections Q1-Q4 that traces, with path:line quotes and printed probe output,
  how EXT-216 reaches SF-002 (chemistry state, winner selection, abstain semantics, corpus reach). Decisive check:
  `grep -n '^## Q'` prints four headings and `git status --porcelain` shows only the three created files.

## Assumptions worked past
- Corpus run used `timeout 280` instead of the task's `600`, to respect the 5-minute command limit; it exited 0.
- Q4's "the Q1 chemistry state": Q1 found `VACUUM_REGULATOR_DIAPHRAGM_RUPTURE`, not the `O2_SENSOR_BIASED_LOW` the task
  expected. The survey reports both cuts (literal O2_SENSOR_BIASED_LOW: 0; actual state: 9, 2 with SF-), plus all 12
  SF-002 verdicts, so Cowork can use either reading.
- The SF- test is `fault_code.startswith("SF-")`; the population is the 311 cases that did not raise (3 raised, ids not printed: OPEN in the survey).
- Probe scripts live in `C:/4DApp/recheck/T-AUD-396/` (outside the clone, per AGENTS.md § Environment).

## Soft finding (recorded, worked past)
- STALE-ANCHOR: R1 Q2 cites `apps/wired/wired/composition.py` for the selection steps; it holds none
  (`grep -c "competition_group\|_within_abstain_margin\|confidence_ceiling\|guard_suppressed" apps/wired/wired/composition.py` → `0`).
  Cited `fault_atlas_router.py`, the aggregator and `perception_contradiction.py` instead. Record:
  `progress_notes/T-AUD-396.blocker.json` (validator `OK`). The header authorises this fourth file, so
  Verification step 2 lists four `??` files, not three.

## VERIFICATION GATE
1. `grep -n '^## Q' apps/wired/audit_tasks/surveys/T-AUD-396_ext216_sensor_override.md` → `22:## Q1`, `80:## Q2`,
   `172:## Q3`, `198:## Q4`. Expected four lines: MET.
2. `git status --porcelain` → `??` for the survey, this note, the RESULT and `T-AUD-396.blocker.json`; nothing tracked
   is modified. Expected "the three created files": the fourth is the header-authorised blocker record (soft finding above).
Previous decisive failure (the absence of an answer to where EXT-216's verdict is decided) is gone: Q1-Q4 answered, two `OPEN:` items with settling commands.
Verdict: CLEAN for the in-scope gates, with the fourth `??` file explained.

## CODE REVIEW
No code changed (R2). Re-read the survey. Every `path:line` was checked with `grep -n` after writing, and three
off-by-one citations were corrected (`sensor_fault.json:85`, `run_suite.py:162-168`, `run_suite.py:184`). Every
number in the survey comes from printed probe output or a quoted line. No commit (R2). Verdict: CLEAN.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → finish | 2026-12-10T13:08:55Z | 2026-12-10T13:15:55Z | 7 | ABSENT (no context meter available) |
