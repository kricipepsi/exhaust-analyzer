# T-AUD-905 progress note

Branch `audit-T-AUD-fixes-20261211`; BASE `0ac512b8` (parallel row T-AUD-890 committed `23d845d3` on top during this session).

## Baseline (base, before any edit)

```
$ git status --porcelain
?? apps/wired/audit_tasks/progress_notes/T-AUD-884.blocker.json
?? apps/wired/audit_tasks/progress_notes/T-AUD-884.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-890.blocker.json
?? apps/wired/audit_tasks/progress_notes/T-AUD-890.md
Preconditions: checked (no MISSING line)
Step 1: REPRO D13 maf_per_litre 0.2 -> SF-004 None, rows [('maf_per_litre', 'gt', 3.5)] vs description: over-report or under-read, below 0.30 or above 3.5 g/s/L
Step 2: 767 passed, 5 skipped in 8.68s
Step 3: (no output)
Step 4: ?? T-AUD-884.blocker.json, ?? T-AUD-884.md (parallel row T-AUD-884)
```

## Readiness

- (a) Starting state matches: branch `audit-T-AUD-fixes-20261211`, only parallel-row files untracked (T-AUD-884, T-AUD-890), both preconditions present.
- (b) Probe D13 prints REPRO for the intended reason: description contains "under-read", SF-004 has no `maf_per_litre lt/le` row, and `maf_per_litre=0.2` scores SF-004 `None`.
- (c) Independently derived: the probe's REPRO condition is `"under-read" in description and not has_low_row and low is None`; with the rows unchanged, the only way to NOREPRO is a description without the substring `under-read`. Expected after: `NOREPRO D13`; suite count unchanged at 767 passed, 5 skipped.
- (d) No contradiction prevents implementation (see the assumption below on the literal "under-read").
- (e) Teach-back: rewrite SF-004's description in `sensor_fault.json` to claim over-report only (above 3.5 g/s/L) and hand the low edge (below 0.30 g/s/L) to LC-003, touching no evidence row. The decisive check is probe D13 printing `NOREPRO D13` while the registry suite stays green.

## Assumptions worked past

- R1 says "say the under-read edge is LC-003's", but the probe REPROs on any description containing the substring `under-read` (which also matches "under-reading"). I name the low edge as "the low-side edge (below 0.30 g/s/L)" owned by LC-003, which carries the R1 meaning without the probe's trigger literal. Not a contradiction: a paraphrase satisfies both. Reviewer can reword if needed.
- Step 2 base count is 767 passed, 5 skipped, not 765 as at authoring: parallel rows on this branch added tests before BASE. The after-count is compared against the measured 767.

## Change

`labs/comlab/registry/rules/sensor_fault.json:159`, SF-004 `description` only: "(over-report or under-read)" → "(over-report)"; "deviation from the OEM warm-idle window (below 0.30 or above 3.5 g/s/L; T-AUD-394)" → "above the OEM warm-idle window (above 3.5 g/s/L; T-AUD-394). The low-side edge (below 0.30 g/s/L) is LC-003's." No evidence row changed; the `\u2014` escapes and LF line endings are kept. Commit `4b135685`.

## VERIFICATION GATE

```
Step 1: NOREPRO D13                         (base: REPRO D13 ...)
Step 2: 767 passed, 5 skipped in 8.98s      (base: 767 passed, 5 skipped; no failed, no error)
Step 3: (no output)
Step 4: M labs/comlab/registry/rules/sensor_fault.json (before commit 1; committed in 4b135685)
        ?? apps/wired/audit_tasks/progress_notes/T-AUD-905.md (this note; committed in commit 2)
R2 pin: tests/test_t_aud_394_maf_warm_idle.py::test_rule_rows_read_per_litre -> 2 passed in 0.68s
JSON:   json.load(sensor_fault.json) -> json ok
```
Previous decisive failure (`REPRO D13`) is absent. No new test (R2). No re-pin was needed (R3 not used).

## CODE REVIEW

- Diff: 1 line, the SF-004 description only (`git show --stat 4b135685`: 1 file, 1+/1-). No evidence row, operator or value touched.
- The text now matches the rows: SF-004 `maf_per_litre gt 3.5`; LC-003 `maf_per_litre lt 0.30` (`lean_condition.json`, "MAF ... under-reading").
- No new domain number: 0.30 and 3.5 were already in the text.
- Probe not edited. Clean.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck, baseline, edit, verify, commit | 2026-12-15T23:03:27Z | 2026-12-15T23:05:05Z | 1.63 | ABSENT |
