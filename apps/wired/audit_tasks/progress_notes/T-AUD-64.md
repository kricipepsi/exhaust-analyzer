# T-AUD-64 — Fix plan G2 sourcing (downstream O2 voltage)

## Readiness challenge
- (a) Starting state matches task: `git branch --show-current` prints `agy/T-AUD-64` (expected per `T-AUD-64.go.txt` in this worktree), `git status --porcelain` is empty, `apps/wired/audit_tasks/codeaudit/sourcing/G2.csv` is absent, `q1.json` and `q2.json` are present in `C:/4DApp/recheck/.firecrawl/aud64`, and preconditions printed `checked`.
- (b) Test fails for intended reason: `sourcing/G2.csv` does not yet exist, so `sourcing_check.py --sheet sourcing/G2.csv --pairs P026 P027 P034 P035 P036 --sources C:/4DApp/recheck/.firecrawl/aud64` cannot open the sheet until it is created.
- (c) Independently derived decisive expected value compared with test: `sourcing_check.py` requires header `pair_id,sourced_value,unit,condition,url,quote,source_file,verdict,note`, all 5 pairs (`P026`, `P027`, `P034`, `P035`, `P036`), verbatim quote (<= 300 chars) and `URL:` present in `q1.json` or `q2.json`, and prints the verdict-count line followed by `SOURCING OK sourcing/G2.csv rows 5`.
- (d) No contradiction or missing decision prevents implementation: `q1.json` and `q2.json` were inspected; non-forum/non-social sources (`gearmedic.net` in `q1.json`, `diagedge.au` and `integrityautoinc.com` in `q2.json`) resolve P026/P027 (`WIKI`: 0.6-0.7 V healthy downstream vs wiki 0.4–0.6 V) and P034/P035/P036 (`CODE`: dead catalyst mirrors upstream 0.1–0.9 V vs code 0.4, 0.5, ~0.45 V flat).
- (e) Teach-back: Create `apps/wired/audit_tasks/codeaudit/sourcing/G2.csv` (UTF-8, `\n` line endings via Python `csv`) recording the sourced value, unit, condition, verbatim quote, URL, source file, verdict, and note for `P026`, `P027`, `P034`, `P035`, and `P036`. The decisive check is `sourcing_check.py` printing the verdict counts and `SOURCING OK sourcing/G2.csv rows 5` with `mismatch_triage.csv` and `labs/` untouched (`0` diff).

## Assumptions worked past
- Worktree branch is `agy/T-AUD-64` instead of `fix/T-AUD-64` as instructed in `C:\4DApp\.agy\T-AUD-64.go.txt` (Cowork promotes to `fix/T-AUD-64` later).
- No git commit/push/switch/checkout will be run per `C:\4DApp\.agy\T-AUD-64.go.txt`.

## Sourcing summary (G2)

| pair | wiki value | code value | sourced value | condition | verdict | url |
|---|---|---|---|---|---|---|
| P026 | 0.4–0.6 V | 0.6-0.7 V | 0.6-0.7 V | closed loop operation (no RPM/load stated) | WIKI | https://www.gearmedic.net/blog/o2-sensor-voltage-read-live-data |
| P027 | 0.4–0.6 V | ~0.6-0.7 V | 0.6-0.7 V | closed loop operation (no RPM/load stated) | WIKI | https://www.gearmedic.net/blog/o2-sensor-voltage-read-live-data |
| P034 | 0.1–0.9 V | 0.4 V | 0.1-0.9 (mirrors upstream) V | waveform check (RPM/load not stated in quote; Integrity Auto states steady 2,500 RPM / steady highway cruise) | CODE | https://www.diagedge.au/blog/p0420-catalyst-efficiency-below-threshold |
| P035 | 0.1–0.9 V | 0.5 V | 0.1-0.9 (mirrors upstream) V | waveform check (RPM/load not stated in quote; Integrity Auto states steady 2,500 RPM / steady highway cruise) | CODE | https://www.diagedge.au/blog/p0420-catalyst-efficiency-below-threshold |
| P036 | 0.1–0.9 V | ~0.45 V | 0.1-0.9 (mirrors upstream) V | waveform check (RPM/load not stated in quote; Integrity Auto states steady 2,500 RPM / steady highway cruise) | CODE | https://www.diagedge.au/blog/p0420-catalyst-efficiency-below-threshold |

- **P026**: GearMedic (`q1.json`) states a healthy downstream sensor hovers around `0.6-0.7V` (corroborated by DiagEdge `q2.json` stating `0.6–0.9 V`), which matches the code's `0.6-0.7 V` (`ERR-CF-010`) and excludes the wiki's `0.4–0.6 V` band, so the verdict is `WIKI`.
- **P027**: GearMedic (`q1.json`) states a healthy downstream sensor hovers around `0.6-0.7V` (corroborated by DiagEdge `q2.json` stating `0.6–0.9 V`), which matches the code's `~0.6-0.7 V` (`ERR-CF-009`) and excludes the wiki's `0.4–0.6 V` band, so the verdict is `WIKI`.
- **P034**: DiagEdge (`q2.json`) states the upstream sensor switches briskly between `0.1 V` and `0.9 V` and a failed catalyst causes the downstream sensor to track the upstream nearly one-for-one (corroborated by GearMedic `q1.json` and Integrity Auto `q2.json`), supporting the wiki's `0.1–0.9 V` mirroring range over the code's `0.4 V` lower `IN_RANGE` edge (`ERR-CF-004`), so the verdict is `CODE`.
- **P035**: DiagEdge (`q2.json`) states the upstream sensor switches briskly between `0.1 V` and `0.9 V` and a failed catalyst causes the downstream sensor to track the upstream nearly one-for-one (corroborated by GearMedic `q1.json` and Integrity Auto `q2.json`), supporting the wiki's `0.1–0.9 V` mirroring range over the code's `0.5 V` upper `IN_RANGE` edge (`ERR-CF-004`), so the verdict is `CODE`.
- **P036**: DiagEdge (`q2.json`) states the upstream sensor switches briskly between `0.1 V` and `0.9 V` and a failed catalyst causes the downstream sensor to track the upstream nearly one-for-one (corroborated by GearMedic `q1.json` and Integrity Auto `q2.json`), supporting the wiki's `0.1–0.9 V` mirroring range over the code's flat `~0.45 V` claim (`ERR-CF-004`), so the verdict is `CODE`.

## VERIFICATION GATE
- Step 1 (`sourcing_check.py --sheet sourcing/G2.csv --pairs P026 P027 P034 P035 P036 --sources C:/4DApp/recheck/.firecrawl/aud64`): PASS — printed `{'WIKI': 2, 'CODE': 3}` and `SOURCING OK sourcing/G2.csv rows 5` with exit code `0`.
- Step 2 (`git diff --name-only -- apps/wired/audit_tasks/codeaudit/mismatch_triage.csv labs` line count and `git status --porcelain`): PASS — printed `0`; only the in-scope files (`sourcing/G2.csv`, `progress_notes/T-AUD-64.md`, `results/RESULT_T-AUD-64.md`) are untracked/created.

## CODE REVIEW
- Checked `apps/wired/audit_tasks/codeaudit/sourcing/G2.csv` against R1-R5: UTF-8, `\n` line endings written with Python's `csv` module, exact 9-column header, all 5 G2 pairs (`P026`, `P027`, `P034`, `P035`, `P036`) present once each, verbatim quotes (127 chars in `q1.json`, 295 chars in `q2.json`, both <= 300 chars) and `URL:` lines from non-forum/non-social sources (`gearmedic.net`, `diagedge.au`), two quantities (healthy downstream vs dead-catalyst downstream) kept apart per R4.
- Checked `mismatch_triage.csv`, `sourcing_check.py`, `$SRC`, and `labs/` are unmodified.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement & verify | 2026-12-06T15:13:52Z | 2026-12-06T15:15:18Z | 1.44 | ABSENT |
