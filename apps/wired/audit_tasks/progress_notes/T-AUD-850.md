# T-AUD-850 progress note

Row: T-AUD-850 (defect T-AUD-675 D4). Branch `audit-T-AUD-fixes-20261211`. BASE `343266c9`.

## Baseline (BASE 343266c9)

First action: `git status --porcelain` empty; branch `audit-T-AUD-fixes-20261211`; `git rev-parse --short HEAD` = `343266c9`.
Preconditions: `checked`, no `MISSING` line.

Verification on BASE:
1. `REPRO D4 no DTC stored, historical_fault_context=HISTORICAL_IDLE_FAULT vs UNKNOWN (payload.py:62 / wiki 00_INDEX.md:171: context 'at DTC storage moment')`
2. labs/dtclab: `599 passed in 9.56s`
3. apps/wired: `284 passed in 62.58s (0:01:02)`
4. `git status --porcelain`: empty

Cited literals checked: `data_fusion_sanitizer.py:98` is the `classify_historical_context(` call (Step 3);
`schemas/payload.py:62` is the comment "load / thermal context at DTC storage moment"; wiki `00_INDEX.md:171` is the
`historical_fault_context` row with the same text. All found where the triage row says.

## Readiness

(a) Starting state matches task: clean tree, branch `audit-T-AUD-fixes-20261211`, BASE `343266c9`, base counts 599 / 284 as authored.
(b) Test fails for intended reason: the era3_014 freeze frame (850 rpm, 15 % load, 90 °C) with no code in `$03`/`$07`/`$0A` classifies as `HISTORICAL_IDLE_FAULT` because Step 3 runs unconditionally; the new test asserts `UNKNOWN`.
(c) Independent expected value: the field is the context "at DTC storage moment" (payload.py:62, wiki 00_INDEX.md:171); with no stored DTC there is no storage moment, so the value is `HistoricalFaultContext.UNKNOWN` (vocabulary.py:102, "none of the above"). With P0507 confirmed (the real era3_014 input) the same frame gives `HISTORICAL_IDLE_FAULT` (rpm 850 < 1000 and load 15 < 30, DTC_VOCABULARY §9) and must not change.
(d) No contradiction or missing decision: R1 pins file and behaviour; UNKNOWN already exists in the enum, so no new domain number.
(e) Teach-back: `DataFusionSanitizer.sanitize` returns `historical_fault_context=UNKNOWN` when the confirmed, pending and permanent lists are all empty, and classifies from the freeze frame otherwise. Decisive check: probe D4 prints `NOREPRO D4`, and the new test's no-code era3_014 case fails on BASE and passes after.

## Assumptions worked past

- "No code in any list" is read as: the three validated lists (`$03`, `$07`, `$0A`) are all empty after the ingestion gate. A pending-only or permanent-only code still counts as a stored code and keeps the freeze-frame classification.
- The new test inlines the era3_014 freeze-frame values (from `audit/logic_20261213/traces/era3_014.json` stage S1 `raw_inputs.dtc`) and calls `DataFusionSanitizer` directly, so the lab suite does not read the audit tree.

## Implementation

Signature unchanged: `DataFusionSanitizer.sanitize(...) -> DTCLabPayload`. No new exception or field.
Approach chosen: guard Step 3 in `sanitize` on `confirmed_dtcs or pending_dtcs or permanent_dtcs`, else
`HistoricalFaultContext.UNKNOWN`. Approach rejected: add a "has DTC" argument to `classify_historical_context`. It
changes a public signature and its unit tests, which is wider than R1.

Red gate on BASE (`tests/test_t_aud_675_d4.py`, 4 tests): 2 failed, 2 passed. Failure line:
`E       AssertionError: assert <HistoricalFa...L_IDLE_FAULT'> == <HistoricalFa...WN: 'UNKNOWN'>` (decisive cases
`test_no_code_in_any_list_gives_unknown`, `test_empty_lists_give_unknown`). Guard cases (stored confirmed / pending-only
code → `HISTORICAL_IDLE_FAULT`) pass on BASE.

Mutant (R1 reverted: `git show 343266c9:<file> > <file>`, then `git restore`): `2 failed, 2 passed`, the same two decisive cases.

R3 re-pin (soft SCOPE, `T-AUD-850.blocker.json`): after R1 the dtclab suite gave `3 failed, 600 passed`:
`test_pipeline_historical_context_cold_start`, `_idle`, `_load` in `tests/integration/test_dtclab_pipeline.py`. Each one
asserted a classified context with `_raw_dtcs_empty()`, which is the D4 defect. Re-pinned to `_raw_dtcs_p0420_only()`.
Assertions are unchanged. Commit `e57c04d7` names the tests.

Commits: `faaca502` (R1 fix + NEW test), `e57c04d7` (R3 re-pin). Parallel rows T-AUD-837/839/842 committed on the same
branch at the same time. I did not touch their files.

## VERIFICATION GATE

1. Probe: `NOREPRO D4 codes=[] ctx=UNKNOWN` (base: `REPRO D4 ...`).
2. labs/dtclab: `603 passed in 7.44s` (base 599 + 4 NEW; no failed or error).
3. apps/wired: `284 passed in 43.73s` (unchanged).
4. `git status --porcelain`: only this row's note (before commit 2). No parallel-row lines remained.
Task-end gates: py_compile ok; `py -m ruff check` all passed (3 files); `ruff --select S` on the sanitizer clean. S101
`assert` hits are in the new test file only, which matches the pytest idiom of every neighbouring test. pyright 0 errors,
0 warnings. Import sanity `from wired import diagnose`: `import ok`. Anti-orphan: no new name was added
(`HistoricalFaultContext.UNKNOWN` already exists). Verdict: CLEAN.

## CODE REVIEW

- Scope: the diff is the Step 3 guard, one import, the NEW test file and three one-line re-pins. Nothing else.
- Contracts: no new payload field. `historical_fault_context` keeps its type. The triage row says no COMLab consumer reads it.
- Provenance: no numeric literal added. The guard cites `# wiki: 00_INDEX.md §0.1` (the "at DTC storage moment" row).
- Boundaries: no cross-lab import.
- Tests: no network. The decisive cases fail on the mutant.
Verdict: CLEAN.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → finish | 2026-12-15T00:11:17Z | 2026-12-15T00:16:59Z | 5.7 | ABSENT |
