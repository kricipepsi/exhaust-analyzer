# T-AUD-62 — Fix plan G1b sourcing (narrowband O2 switching frequency)

## Readiness challenge
- (a) Starting state matches task: `git branch --show-current` prints `agy/T-AUD-62` (expected per `T-AUD-62.go.txt` in this worktree), `git status --porcelain` is empty, `apps/wired/audit_tasks/codeaudit/sourcing/G1b.csv` is absent, `q1.json` and `q2.json` are present in `C:/4DApp/recheck/.firecrawl/aud62`, and preconditions printed `checked`.
- (b) Test fails for intended reason: `sourcing/G1b.csv` does not yet exist, so `sourcing_check.py --sheet sourcing/G1b.csv --pairs P018 P019 --sources C:/4DApp/recheck/.firecrawl/aud62` cannot open the sheet until it is created.
- (c) Independently derived decisive expected value compared with test: `sourcing_check.py` requires header `pair_id,sourced_value,unit,condition,url,quote,source_file,verdict,note`, exactly the 2 pairs (`P018`, `P019`), verbatim quote and `URL:` present in `q2.json` (or `q1.json`), and prints `SOURCING OK sourcing/G1b.csv rows 2` preceded by the verdict counts.
- (d) No contradiction or missing decision prevents implementation: `q1.json` and `q2.json` were inspected; PicoAuto (`q2.json`, a tool-maker page preferred per R3) states `around 1 cycle per second` (~1 Hz, full cycles) at normal operating temperature during steady-state idle, light load, or cruise, which resolves both P018 and P019 under warm idle as `WIKI`.
- (e) Teach-back: Create `apps/wired/audit_tasks/codeaudit/sourcing/G1b.csv` (UTF-8, `\n` line endings via Python `csv`) recording the sourced value, unit, condition, verbatim quote, URL, source file, verdict, and note for `P018` and `P019`. The decisive check is `sourcing_check.py` printing the verdict counts and `SOURCING OK sourcing/G1b.csv rows 2` with `mismatch_triage.csv` and `labs/` untouched (`0` diff).

## Assumptions worked past
- Worktree branch is `agy/T-AUD-62` instead of `fix/T-AUD-62` as instructed in `C:\4DApp\.agy\T-AUD-62.go.txt` (Cowork promotes to `fix/T-AUD-62` later).

## Sourcing summary (G1b)

| pair | wiki value | code value | sourced value | condition | verdict | url |
|---|---|---|---|---|---|---|
| P018 | 2–5 Hz (MPI engine) | 1-2 Hz (warm idle, ideal) | ~1 Hz | warm steady-state idle, light load, or cruise | WIKI | https://www.picoauto.com/library/automotive-guided-tests/sensors/oxygen/AGT-022-oxygen-zirconia-output/ |
| P019 | 2–5 Hz (MPI engine) | > 0.5 Hz (warm idle, healthy) | ~1 Hz | warm steady-state idle, light load, or cruise | WIKI | https://www.picoauto.com/library/automotive-guided-tests/sensors/oxygen/AGT-022-oxygen-zirconia-output/ |

- **P018**: PicoAuto (`q2.json`) states `around 1 cycle per second` (~1 Hz full cycles) at normal operating temperature during steady-state idle, light load, or cruise, which falls inside the code's `1-2 Hz` warm-idle ideal band and below the unconditioned `2–5 Hz` wiki band (2500 rpm MPI rates do not decide an idle value), so the verdict is `WIKI`.
- **P019**: PicoAuto (`q2.json`) states `around 1 cycle per second` (~1 Hz full cycles) at normal operating temperature during steady-state idle, light load, or cruise, which supports the code's `> 0.5 Hz` warm-idle healthy floor and contradicts the unconditioned `2–5 Hz` wiki band (2500 rpm rates do not decide an idle value), so the verdict is `WIKI`.

Rates stated across non-forum/non-social/non-video sources in `$SRC` (bounds for P020): PicoAuto (`q2.json`) states `around 1 cycle per second` (~1 Hz, full cycles) at warm steady-state idle/light load/cruise; Autotap PDF (`q1.json`) states at `2500 rpm` `once per second` (1 transition/s = 0.5 Hz full cycle) for feedback carburetors, `2 to 3 times per second` (1–1.5 Hz full cycles) for TBI, and `5 to 7 times per second` (2.5–3.5 Hz full cycles) for MPI (plus `< 100 ms` lean-to-rich propane response at idle); Interro Systems/Scribd (`q2.json`) states `one every two seconds to five per second` cross counts (0.25–2.5 Hz full cycles) at `~2500 RPM` and `< 100 ms` snap-throttle response; MechanicRank (`q2.json`) states `Several crosses per second` warm at `2,500 RPM`; Smog-Tech Training (`q2.json`) states `< 100 ms` lean-to-rich transition at `2000 RPM` (no Hz rate).

## VERIFICATION GATE
- Step 1 (`sourcing_check.py --sheet sourcing/G1b.csv --pairs P018 P019 --sources C:/4DApp/recheck/.firecrawl/aud62`): PASS — printed `{'WIKI': 2}` and `SOURCING OK sourcing/G1b.csv rows 2` with exit code `0`.
- Step 2 (`git diff --name-only -- apps/wired/audit_tasks/codeaudit/mismatch_triage.csv labs` line count and `git status --porcelain`): PASS — printed `0`; only the in-scope files (`sourcing/G1b.csv`, `progress_notes/T-AUD-62.md`, `results/RESULT_T-AUD-62.md`) are untracked/created.

## CODE REVIEW
- Checked `apps/wired/audit_tasks/codeaudit/sourcing/G1b.csv` against R1-R5: UTF-8, `\n` line endings written with Python's `csv` module, exact 9-column header, both G1b pairs (`P018`, `P019`) present once each, verbatim 89-char quote and `URL:` from PicoAuto in `q2.json`, unit (`Hz`, full cycles) and condition (`warm steady-state idle, light load, or cruise`) stated, and `note` explicitly states full cycles vs 2500 rpm rates.
- Checked `mismatch_triage.csv`, `sourcing_check.py`, `$SRC`, and `labs/` are unmodified.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement & verify | 2026-12-06T15:06:15Z | 2026-12-06T15:07:25Z | 1.17 | ABSENT |
