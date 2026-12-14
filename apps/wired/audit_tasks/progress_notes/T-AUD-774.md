# T-AUD-774 progress note

## Baseline

- First action (`git status --porcelain`): ` M labs/gaslab/docs/BDD_GASLab.md`, `?? apps/wired/audit_tasks/progress_notes/T-AUD-678.md`,
  `?? apps/wired/audit_tasks/progress_notes/T-AUD-723.md`, `?? labs/gaslab/tests/unit/test_t_aud_723_bdd_orphans.py`
  (parallel rows; left alone).
- Branch `audit-T-AUD-fixes-20261211`; `BASE` = `ece6a08a`; `check_area.py T-AUD-774 --list | wc -l` = `5`.
- P1: `wc -l` on the list = 1072 total (3 + 615 + 253 + 10 + 191). P2: `grep -c '^[1-7]\. \*\*' CHARTER.md` = 7.
- Preconditions: `checked`, no `MISSING` line.

## Readiness

- (a) Starting state matches: branch, `--list` = 5 files / 1072 lines, 7 classes. The pinned sha `b2f3636c` differs
  from the tip `ece6a08a`; the pinned counts still match, so no stop.
- (b) No test exists yet for this row: the "test" is `check_area.py T-AUD-774`, which today exits 1 with `ERROR no area
  file` (the area file does not exist).
- (c) Decisive expected value derived independently: `OK area T-AUD-774: 5 modules read, ...` needs all 5 `--list`
  paths in `## Modules read` and every reproduced row's probe printing `REPRO D<n>` with exit 0.
- (d) No contradiction. The charter leads for this area are L1 (delta order) and L2 (`enable_delta_v2` dead branches).
- (e) Teach-back: I write one area file that rules L1..L2 and lists each logic defect in the 5 in-scope modules with a
  probe per reproduced defect. The decisive check is Verification step 1 printing the OK line with exit 0, and step 2
  printing `ERROR missing module` with exit 1 on the red copy.

## Assumptions worked past

- `PowerLossAnalytics.compute` and `DeltaEngine.compute_delta_signature` have no production caller reachable through
  `diagnose()` (T-AUD-671 D11 and D2; `composition.py:255` builds `LabPipelineAggregator` without `enable_delta_v2`).
  So every defect in those modules is at most MEDIUM (R4, direct call only).
- Two candidates are intentional and tested, so they are not defects: `EGR_STUCK_CLOSED` not emitted on a no-load NOx
  rise (T-AUD-513, `test_delta_engine.py:489`), and `RICH_ATTENUATING` with `target_fault_family=None`
  (T-AUD-614, `test_delta_engine.py:631`). Only the leftover dead mapping of `EGR_STUCK_CLOSED` is recorded (LOW).
- The probes add `labs/comlab`, `apps/wired`, `apps/ui` to `sys.path`, as the T-AUD-671 probes do.
- HEAD moved during the run from `ece6a08a` to `dee9f4f3` (parallel commits for T-AUD-678 and T-AUD-723).
  `git diff --quiet ece6a08a HEAD -- labs/comlab/comlab/analytics labs/comlab/comlab/observability labs/comlab/comlab/core`
  is clean, so the read is valid at the new tip; the area header records `dee9f4f3`.
- D3 expected behaviour: the code is silent on an absent HC with CO/CO2/O2 present. I took the module's own rule (an
  absent channel is not gas-gated) and CHARTER class 3 (absence is not a value) as the source.
- D7: the direction (lean voltage must give lambda > 1.0) has a repo source (§12.1); the lean lambda value does not, so
  the probe checks only the direction.

## VERIFICATION GATE

| step | command | expected | observed |
|---|---|---|---|
| 1 | `check_area.py T-AUD-774` | `OK area T-AUD-774: 5 modules read, ...`, `exit=0` | `OK area T-AUD-774: 5 modules read, 10 defects (9 reproduced, 1 unreproduced)`, `exit=0` |
| 2 | red copy without the first `## Modules read` row, `--no-probes` | `ERROR missing module`, `exit=1` | `ERROR missing module labs/comlab/comlab/analytics/__init__.py`, `exit=1` |
| 3 | `git status --porcelain` | this row's files only | `?? apps/wired/audit_tasks/progress_notes/T-AUD-774.md`, `?? audit/logic_20261213/areas/T-AUD-774.md`, `?? audit/logic_20261213/probes/T-AUD-774/` |

Previous decisive failure absent: before this row `check_area.py T-AUD-774` had no area file to read (`ERROR no area file`).
Each probe was also run alone: D1..D9 print `REPRO D<n>` and exit 0.
`py -m ruff check` and `py -m ruff check --select S` on the 9 probes: `All checks passed!` (both).

## CODE REVIEW

- Probes are stdlib plus the app packages, write no file, open no network. D1 runs `diagnose()` on the 3 charter traces;
  the others call the module directly. D1 restores the patched method in `finally`.
- Each probe has a live NOREPRO side: D5 was checked to produce a ΔTrim profile at `STRESS_IDLE` and a Δgas profile
  at `REGULATORY_HIGH_IDLE` (each alone), so a fix that fuses them turns it green. D6 is a static AST check of
  `_match_gas_profile`; it turns green when the dead mapping is removed or the branch returns.
- No engine, lab, UI, corpus, charter, checker or ledger file was edited (R7).

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to finish line | 2026-12-14T11:12:03Z | 2026-12-14T11:18:05Z | 6.0 | ABSENT |

Duration computed with a `datetime` one-liner on the two `date -u` readings. Context use is not exposed to me: ABSENT.

Evidence for two claims above (run 11:18Z): D5's `_request(bucket)` over all buckets gives `STRESS_IDLE` -> trim
`VACUUM_LEAK` / gas `ABSTAIN`, `REGULATORY_HIGH_IDLE` -> trim `ABSTAIN` / gas `WORN_VALVE_SEALS`, the other 3 -> both
`ABSTAIN`, all `trusted=True`. `check_area.py T-AUD-774 --md <absent path> --no-probes` prints `ERROR no area file ...`
and exits 1.
