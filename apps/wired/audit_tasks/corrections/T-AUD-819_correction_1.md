# T-AUD-819 correction 01 (Windows Cowork, 2026-12-15)

Hand-back B72 (SCOPE x2 hard, STATE-MISMATCH soft; upheld, owner COWORK). `PerformanceAnalytics.severity_level` is
typed by the `SeverityLit` Literal in `comlab/schemas/response.py`, so `NOT_ASSESSED` fails validation; and
`test_abort_incomplete.py:111` pins the defect (`OPTIMAL_HEALTH`). Neither file was in scope.

Cowork rehearsal on a scratch worktree with R1+R2+Literal: comlab 2 failed (`test_fatal_gate_output_fields_pinned`,
`test_wiki_drift_guard[SeverityLevel]`) / 1170 passed; wired 284; ui 147. New R5 (a-d) covers the Literal, the OBD
vocabulary §10 line the drift guard reads, the drift count 3 -> 4 and the abort pin. Lost alternative: map aborted
sessions to an existing band (none is honest: every band claims a health state).
