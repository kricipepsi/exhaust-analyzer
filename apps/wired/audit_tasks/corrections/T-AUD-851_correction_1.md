# T-AUD-851 correction 01 (Windows Cowork, 2026-12-15)

Hand-back B83 (UNSATISFIABLE, hard, upheld, owner COWORK). The triage let the row choose "reject or non-PASSED";
the module rejects by `ValueError`, which crashes the probe (no try/except), and no non-PASSED state exists for a
non-finite margin. Ruling R1a: reject with `ValueError`; the probe's after-state is that traceback, not NOREPRO.
Lost alternative: a new monitor state (no wiki basis).
