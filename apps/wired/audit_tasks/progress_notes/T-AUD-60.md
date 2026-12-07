# T-AUD-60 — Fix plan G1a sourcing (narrowband O2 thresholds)

## Readiness challenge
- (a) Starting state matches task: `git branch --show-current` prints `agy/T-AUD-60` (expected per `T-AUD-60.go.txt` in this worktree), `git status --porcelain` is empty, `apps/wired/audit_tasks/codeaudit/sourcing/G1a.csv` is absent, `q1.json` and `q2.json` are present in `C:/4DApp/recheck/.firecrawl/aud60`, and preconditions printed `checked`.
- (b) Test fails for intended reason: `sourcing/G1a.csv` does not yet exist, so `sourcing_check.py --sheet sourcing/G1a.csv --pairs P015 P016 P017 P021 P022 P106 --sources C:/4DApp/recheck/.firecrawl/aud60` cannot open the sheet until it is created.
- (c) Independently derived decisive expected value compared with test: `sourcing_check.py` requires header `pair_id,sourced_value,unit,condition,url,quote,source_file,verdict,note`, exactly the 6 pairs (`P015`, `P016`, `P017`, `P021`, `P022`, `P106`), and prints `SOURCING OK sourcing/G1a.csv rows 6` preceded by the verdict counts.
- (d) No contradiction or missing decision prevents implementation: `q1.json` and `q2.json` were read and inspected; none of the maker/tool-maker/technical pages (DENSO, Fluke, AA1Car, Autotechnician) state the specific stuck-rich, biased-low, biased-high, or stoich-band thresholds, so R2/R4 cleanly mandate `UNSOURCED` with empty `quote`, `url`, `source_file` and explanatory `note`.
- (e) Teach-back: Create `apps/wired/audit_tasks/codeaudit/sourcing/G1a.csv` (UTF-8, `\n` line endings via Python `csv`) recording the sourced value, verdict, and source evidence (or `UNSOURCED` with missing-quantity note) for the six G1a pairs (`P015`, `P016`, `P017`, `P021`, `P022`, `P106`). The decisive check is `sourcing_check.py` printing the verdict counts and `SOURCING OK sourcing/G1a.csv rows 6` with `mismatch_triage.csv` and `labs/` untouched (`0` diff).

## Assumptions worked past
- Worktree branch is `agy/T-AUD-60` instead of `fix/T-AUD-60` as instructed in `C:\4DApp\.agy\T-AUD-60.go.txt` (Cowork promotes to `fix/T-AUD-60` later).
- For `UNSOURCED` rows, `sourced_value`, `unit`, and `condition` are left empty (with `url`, `quote`, `source_file` empty per R2 and `sourcing_check.py`), while `note` states the specific quantity and condition missing from `$SRC`.

## Sourcing summary (G1a)

| pair | wiki value | code value | sourced value | verdict | url |
|---|---|---|---|---|---|
| P015 | > 0.85 V | > 0.7 V | | UNSOURCED | |
| P016 | > 0.85 V | > 0.80 V | | UNSOURCED | |
| P017 | > 0.85 V | >= 0.8 V | | UNSOURCED | |
| P021 | < 0.4 V | <= 0.35 V | | UNSOURCED | |
| P022 | > 0.6 V | >= 0.55 V | | UNSOURCED | |
| P106 | 0.51 - 0.59 V | 0.50 V | | UNSOURCED | |

- **P015**: No quote in `q1.json` or `q2.json` states a stuck-rich diagnostic threshold (`> 0.85 V` vs `> 0.7 V`), as DENSO only illustrates a fixed `1 V` reading and Fluke/AA1Car/Autotechnician only describe normal `0.1-0.9 V` swings or an `0.8 V` test example, so the pair is `UNSOURCED`.
- **P016**: No quote in `q1.json` or `q2.json` states a stuck-rich diagnostic threshold (`> 0.85 V` vs `> 0.80 V`), as the fetched pages only give general switching ranges (`0.1-0.9 V`) or an illustrative `1 V` / `0.8 V` stuck example, so the pair is `UNSOURCED`.
- **P017**: No quote in `q1.json` or `q2.json` states a stuck-rich gating threshold (`> 0.85 V` vs `>= 0.8 V`), as none of the fetched pages define a `STUCK_RICH` gating cutoff, so the pair is `UNSOURCED`.
- **P021**: No quote in `q1.json` or `q2.json` states a biased-low lean voltage threshold (`< 0.4 V` vs `<= 0.35 V`), as the fetched pages only state general lean readings (`0.1-0.2 V`) and the `0.45 V` stoichiometric pivot, so the pair is `UNSOURCED`.
- **P022**: No quote in `q1.json` or `q2.json` states a biased-high rich voltage threshold (`> 0.6 V` vs `>= 0.55 V`), as the fetched pages only state general rich readings (`0.8-0.9 V`) and the `0.45 V` stoichiometric pivot, so the pair is `UNSOURCED`.
- **P106**: No quote in `q1.json` or `q2.json` states the `0.51 - 0.59 V` stoichiometric rich-side band or a `0.50 V` upper bound for lambda `1.00`, as Fluke and AA1Car only state the `~0.45 V` stoichiometric pivot and Autotechnician states `450-500 mV` ECM bias voltage, so the pair is `UNSOURCED`.

## VERIFICATION GATE
- Step 1 (`sourcing_check.py --sheet sourcing/G1a.csv --pairs P015 P016 P017 P021 P022 P106 --sources C:/4DApp/recheck/.firecrawl/aud60`): PASS — printed `{'UNSOURCED': 6}` and `SOURCING OK sourcing/G1a.csv rows 6` with exit code `0`.
- Step 2 (`git diff --name-only -- apps/wired/audit_tasks/codeaudit/mismatch_triage.csv labs` line count and `git status --porcelain`): PASS — printed `0`; only the in-scope files (`sourcing/G1a.csv`, `progress_notes/T-AUD-60.md`, `results/RESULT_T-AUD-60.md`) are untracked/created.

## CODE REVIEW
- Checked `apps/wired/audit_tasks/codeaudit/sourcing/G1a.csv` against R1-R5: UTF-8, `\n` line endings written with Python's `csv` module, exact 9-column header, all 6 G1a pairs present once each, `UNSOURCED` rows have empty `quote`, `url`, and `source_file` and a specific missing-quantity `note`.
- Checked `mismatch_triage.csv`, `sourcing_check.py`, `$SRC`, and `labs/` are unmodified.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement & verify | 2026-12-06T08:49:08Z | 2026-12-06T08:50:11Z | 1.05 | ABSENT |
