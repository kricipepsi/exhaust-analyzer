# T-AUD-716 — authoring sidecar (Windows Cowork, 2026-12-13)

Input: ledger row T-AUD-716 (triage T-AUD-685..688 of `repo/audit/FINDINGS_BASELINE_20261213.md`). Pre-authored for the
overnight loop (operator 2026-12-13: "prepare tasks for overnight loop - pre-author 20 tasks"). Tier 2; runs on Opus
5.5 medium headless (Hydrogen lane out of quota). Code rows get a second review (Codex or lane).

### Verified context ###
1. Probe F-D2-9 on 5e307a5b: won_not_start -> all flags False, reasons=().

### Rulings and the tradeoff that lost ###
- A reason, flags unchanged. Lost: raise on unknown; the router runs on every request and a raise aborts the diagnosis.
- Registers and facts are resynced by Cowork after acceptance. Lost: the row resyncs them itself (T-AUD-569 pattern);
  that serialises every row on FACTS.csv and blocks parallel runs.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | on base 5e307a5b: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 2 | RAN | base `1093 passed, 5 skipped` on 5e307a5b (2026-12-13) |
| step 3 | DEFERRED | clean for this row's files |

### Exclusivity ###
Edits COMLab symptom_router.py only. T-AUD-745 runs after it.

### Progress hook ###
T-AUD-716: unknown engine_state -> reason + WARNING; probe F-D2-9 gone.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
- 01 (2026-12-14, Cowork, hand-back B53 upheld): R1 used a free-form reason string; reasons is the closed LabRoutingDirectiveReason enum. R1 now adds member UNKNOWN_ENGINE_STATE and logs the raw value at WARNING; +vocabulary.py, +test_symptom_router.py. Lost alternative: widen reasons to str (loses the typed schema the UI and aggregator rely on).
