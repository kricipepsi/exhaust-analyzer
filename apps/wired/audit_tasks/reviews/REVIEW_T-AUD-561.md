# REVIEW T-AUD-561 — survey of the 9 OPEN Table B corpus routes (docs row)

Verdict: ACCEPT, score 5. Docs-only row: no second-model review (CLAUDE.md step 6).

Facts: commit da63afb0 adds only `surveys/T-AUD-561_open_routes.md`, the note and the RESULT; tree clean; no code
changed. Each OPEN case has a class line and a `file.py::function` anchor; each proposal names its source line and the
cases it fixes; code proposals were measured with variants (P1 V3: FAIL->PASS 2, PASS->FAIL 0; P2 V4: 1 and 0); the
broad V1 (net 0, 13/13) and the inert V2 are recorded as rejected.

Successor rows registered from the proposals (strict split): T-AUD-568 (P1), T-AUD-569 (P2), T-AUD-570 (P3),
T-AUD-571 (P4), T-AUD-572 (P5), T-AUD-573 (P6), T-AUD-574 (fault_code namespace decision).
