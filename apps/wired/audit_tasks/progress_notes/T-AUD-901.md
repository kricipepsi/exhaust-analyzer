# T-AUD-901 progress note

## Baseline
- First action (2026-12-15T23:19:29Z): branch `audit-T-AUD-fixes-20261211`, `BASE` = `1cbba12d`.
- `git status --porcelain` at start held only parallel-row files: ` M apps/wired/wired/composition.py`,
  `?? apps/wired/tests/test_t_aud_676_d4.py`, progress notes and blockers of T-AUD-893, 895, 900. None is this row's.
- Preconditions: `checked`, no `MISSING` line.
- Verification on base:
  - Step 1: `16:- A first-time exporter connection failure logs a single WARNING and falls`; `114:        except ImportError as exc:`. No `not detected` line.
  - Step 2: `1286 passed, 5 skipped in 21.29s`.
  - Step 3: parallel-row lines only (`M  apps/wired/audit_tasks/results/RESULT_T-AUD-900.md`, ` M apps/wired/wired/composition.py`,
    T-AUD-893/895 notes and blockers, `RESULT_T-AUD-893.md`, `apps/wired/tests/test_t_aud_676_d4.py`).

## Readiness challenge
- (a) Starting state matches: branch and clean scope as expected; the only status lines are parallel rows' files.
- (b) No test (R2: docstring only). The defect shows in Step 1: the docstring at `:16-18` promises a connection-failure fallback.
- (c) Independent reading of `_initialise_provider_once` (`:92-151`): it returns False only at `except ImportError` (`:114`)
  and at `except Exception` around provider/exporter construction (`:142`). `OTLPSpanExporter` with gRPC connects lazily, so
  no connection is tried at init. Expected after: Step 1 shows `ImportError` and `not detected` in the docstring, no `connection failure`.
- (d) No contradiction prevents implementation.
- (e) Teach-back: rewrite the third contract bullet of the `_tracer.py` module docstring so it names the two real fallback
  causes and says a missing collector is not detected at init (the exporter drops its spans). The decisive check is Step 1's
  grep, plus Step 2 with no `failed`/`error`.

## Assumptions worked past
- Step 2 base count is `1286 passed, 5 skipped`, not the `1273 passed, 5 skipped` at authoring. SOFT: parallel rows on this
  branch added tests since authoring; this row adds none, so the after count must equal the base count I measured (1286).
- Step 2 names `timeout -k 10 600`; AGENTS.md caps a command at 5 minutes. I ran it with `timeout -k 10 290`. The suite
  takes about 21 s, so the cap never binds.

## Change
- `labs/comlab/comlab/observability/_tracer.py` module docstring, old `:16-18` bullet replaced by two bullets: fallback to
  no-op only in `_initialise_provider_once` on an SDK `ImportError` or an error while the provider or exporter is built;
  a missing collector is not detected at init (gRPC connects lazily) and the exporter drops the spans. No code changed.
  The `Vault/` copy was left alone (R1).
- Commit 1: `c9809937 docs(T-AUD-901): tracer docstring names the real no-op fallbacks (T-AUD-774 D10)`.

## VERIFICATION GATE
- Step 1 after: `17:  \`ImportError\` of the SDK, or on an error while the provider or exporter`;
  `20:- A missing collector is not detected at init: the gRPC exporter connects`; `118:        except ImportError as exc:`.
  No `connection failure` line (the base line 16 is gone). PASS.
- Step 2 after: `1286 passed, 5 skipped in 15.85s` = base count, no `failed`/`error`. PASS.
- Step 3 after commit 1: only parallel-row lines (`T-AUD-895.blocker.json`, `T-AUD-895.md`) and this note (committed in
  commit 2). PASS.
- Inner loop: `py_compile` OK; `py -m ruff check` and `--select S`: `All checks passed!`.

## CODE REVIEW
- Diff: 7 insertions, 3 deletions, docstring only. Read against `_initialise_provider_once` (`:96-155` after the edit):
  `return False` only at `except ImportError` and at `except Exception` around `TracerProvider`/`BatchSpanProcessor`/
  `OTLPSpanExporter` construction. The docstring now says exactly that. The "single WARNING" claim holds: each path logs
  once and `_init_done` blocks a retry. No finding.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| whole session | 2026-12-15T23:19:29Z | 2026-12-15T23:21:11Z | 1.7 (102 s, computed) | ABSENT |
