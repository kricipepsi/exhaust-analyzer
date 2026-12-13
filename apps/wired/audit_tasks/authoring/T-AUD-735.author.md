# T-AUD-735 — authoring sidecar (Windows Cowork, 2026-12-13, batch 2)

Input: ledger row T-AUD-735 (triage T-AUD-685..688 of `repo/audit/FINDINGS_BASELINE_20261213.md`). Pre-authored for the
overnight loop (operator 2026-12-13: "pre-author additional 20 tasks for overnight loop", second batch). Tier 2;
runs on the agy lane, Neon medium. Code row: second review by Codex gpt-6.2-sol medium.

### Verified context ###
1. labs/comlab/pyproject.toml:41 `testpaths = ["tests"]`.
2. F-P2-1 on ffdc5aa1: `labs/comlab/registry/tests: 49 test files; collected by baseline: False`.
3. Running `registry tests` on ffdc5aa1 rewrote case_library.html (seen 2026-12-13, restored).

### Rulings and the tradeoff that lost ###
- Testpaths, not a new gate script. Lost: a separate registry gate; one more command nobody runs.
- Registers and facts are resynced by Cowork after acceptance. Lost: the row resyncs them itself (T-AUD-569 pattern);
  that serialises every row on FACTS.csv and blocks parallel runs.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | on base ffdc5aa1: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 2 | RAN | on base ffdc5aa1: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 3 | DEFERRED | clean for this row's files |

### Exclusivity ###
Edits COMLab pyproject testpaths and the render test (maybe the renderer). After T-AUD-743 (lab pyprojects), T-AUD-696 (registry/tests) and T-AUD-745 (registry comments).

### Progress hook ###
T-AUD-735: comlab plain pytest collects registry/tests; html untouched.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)
